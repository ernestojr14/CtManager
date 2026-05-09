from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from functools import wraps
from extensions import db
from models.models import User, Cita, Paquete, Producto
import datetime

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


# ─── Decorator ───────────────────────────────────────────────────
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash("Acceso denegado. Solo administradores.", "danger")
            return redirect(url_for("main.index"))
        return f(*args, **kwargs)
    return decorated_function


# ─── Dashboard ───────────────────────────────────────────────────
@admin_bp.route("/dashboard")
@login_required
@admin_required
def dashboard():
    total_users = User.query.filter_by(rol="cliente").count()
    total_citas = Cita.query.count()
    citas_pendientes = Cita.query.filter_by(estado="pendiente").count()
    citas_completadas = Cita.query.filter_by(estado="completada").count()
    productos_bajo_stock = Producto.query.filter(
        Producto.cantidad <= Producto.stock_minimo
    ).count()
    citas_recientes = (
        Cita.query
        .order_by(Cita.fecha_creacion.desc())
        .limit(5)
        .all()
    )
    return render_template(
        "panel_admin.html",
        total_users=total_users,
        total_citas=total_citas,
        citas_pendientes=citas_pendientes,
        citas_completadas=citas_completadas,
        productos_bajo_stock=productos_bajo_stock,
        citas_recientes=citas_recientes,
        title="Panel Admin",
    )


# ─── Citas ───────────────────────────────────────────────────────
@admin_bp.route("/citas")
@login_required
@admin_required
def ver_citas():
    estado_filter = request.args.get("estado", "")
    query = Cita.query.order_by(Cita.fecha.asc(), Cita.hora.asc())
    if estado_filter:
        query = query.filter_by(estado=estado_filter)
    citas = query.all()
    return render_template(
        "admin_citas.html",
        citas=citas,
        estado_filter=estado_filter,
        title="Todas las Citas",
    )


@admin_bp.route("/citas/estado/<int:cita_id>", methods=["POST"])
@login_required
@admin_required
def cambiar_estado(cita_id):
    cita = Cita.query.get_or_404(cita_id)
    nuevo_estado = request.form.get("estado")
    estados_validos = ["pendiente", "confirmada", "completada", "cancelada"]
    if nuevo_estado in estados_validos:
        cita.estado = nuevo_estado
        db.session.commit()
        flash(f"Cita #{cita_id} actualizada a '{nuevo_estado}'.", "success")
    else:
        flash("Estado invalido.", "danger")
    return redirect(url_for("admin.ver_citas"))


# ─── Usuarios ────────────────────────────────────────────────────
@admin_bp.route("/usuarios")
@login_required
@admin_required
def ver_usuarios():
    usuarios = (
        User.query
        .filter_by(rol="cliente")
        .order_by(User.fecha_registro.desc())
        .all()
    )
    return render_template("admin_usuarios.html", usuarios=usuarios, title="Usuarios Registrados")


# ─── Inventario ──────────────────────────────────────────────────
@admin_bp.route("/inventario")
@login_required
@admin_required
def inventario():
    categoria_filter = request.args.get("categoria", "")
    query = Producto.query.order_by(Producto.categoria, Producto.nombre)
    if categoria_filter:
        query = query.filter_by(categoria=categoria_filter)
    productos = query.all()
    categorias = db.session.query(Producto.categoria).distinct().order_by(Producto.categoria).all()
    categorias = [c[0] for c in categorias]
    bajo_stock = Producto.query.filter(Producto.cantidad <= Producto.stock_minimo).count()
    return render_template(
        "admin_inventario.html",
        productos=productos,
        categorias=categorias,
        categoria_filter=categoria_filter,
        bajo_stock=bajo_stock,
        title="Inventario",
    )


@admin_bp.route("/inventario/agregar", methods=["GET", "POST"])
@login_required
@admin_required
def agregar_producto():
    from forms.forms import ProductoForm
    form = ProductoForm()
    if form.validate_on_submit():
        producto = Producto(
            nombre=form.nombre.data.strip(),
            categoria=form.categoria.data.strip(),
            descripcion=form.descripcion.data.strip() if form.descripcion.data else None,
            cantidad=form.cantidad.data,
            unidad=form.unidad.data.strip(),
            stock_minimo=form.stock_minimo.data,
            precio_unitario=form.precio_unitario.data,
            proveedor=form.proveedor.data.strip() if form.proveedor.data else None,
        )
        db.session.add(producto)
        db.session.commit()
        flash(f"Producto '{producto.nombre}' agregado al inventario.", "success")
        return redirect(url_for("admin.inventario"))
    return render_template("admin_producto_form.html", form=form, modo="Agregar", title="Agregar Producto")


@admin_bp.route("/inventario/editar/<int:producto_id>", methods=["GET", "POST"])
@login_required
@admin_required
def editar_producto(producto_id):
    from forms.forms import ProductoForm
    producto = Producto.query.get_or_404(producto_id)
    form = ProductoForm(obj=producto)
    if form.validate_on_submit():
        producto.nombre = form.nombre.data.strip()
        producto.categoria = form.categoria.data.strip()
        producto.descripcion = form.descripcion.data.strip() if form.descripcion.data else None
        producto.cantidad = form.cantidad.data
        producto.unidad = form.unidad.data.strip()
        producto.stock_minimo = form.stock_minimo.data
        producto.precio_unitario = form.precio_unitario.data
        producto.proveedor = form.proveedor.data.strip() if form.proveedor.data else None
        producto.fecha_actualizacion = datetime.datetime.utcnow()
        db.session.commit()
        flash(f"Producto '{producto.nombre}' actualizado.", "success")
        return redirect(url_for("admin.inventario"))
    return render_template("admin_producto_form.html", form=form, modo="Editar", producto=producto, title="Editar Producto")


@admin_bp.route("/inventario/eliminar/<int:producto_id>", methods=["POST"])
@login_required
@admin_required
def eliminar_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    nombre = producto.nombre
    db.session.delete(producto)
    db.session.commit()
    flash(f"Producto '{nombre}' eliminado del inventario.", "info")
    return redirect(url_for("admin.inventario"))


# ─── API: horas ocupadas para una fecha (usado por JS en agendar) ─
@admin_bp.route("/api/horas-ocupadas")
def horas_ocupadas():
    fecha_str = request.args.get("fecha", "")
    try:
        fecha = datetime.date.fromisoformat(fecha_str)
    except ValueError:
        return jsonify([])
    citas = Cita.query.filter(
        Cita.fecha == fecha,
        Cita.estado.in_(["pendiente", "confirmada"]),
    ).all()
    horas = [c.hora.strftime("%H:%M") for c in citas]
    return jsonify(horas)

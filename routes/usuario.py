from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from extensions import db
from models.models import Cita, Paquete
from forms.forms import CitaForm
import datetime

usuario_bp = Blueprint("usuario", __name__)


@usuario_bp.route("/dashboard")
@login_required
def dashboard():
    mis_citas = (
        Cita.query
        .filter_by(user_id=current_user.id)
        .order_by(Cita.fecha.desc())
        .all()
    )
    paquetes = Paquete.query.all()
    return render_template("panel_usuario.html", citas=mis_citas, paquetes=paquetes, title="Mi Panel")


@usuario_bp.route("/agendar", methods=["GET", "POST"])
@login_required
def agendar():
    form = CitaForm()
    paquetes = Paquete.query.all()
    form.paquete_id.choices = [(p.id, f"{p.nombre} - ${p.precio:.2f}") for p in paquetes]

    if form.validate_on_submit():
        fecha = form.fecha.data
        hora  = form.hora.data

        # ── 1. Fecha no puede ser en el pasado ──
        if fecha < datetime.date.today():
            flash("La fecha debe ser hoy o en el futuro.", "warning")
            return render_template("agendar.html", form=form, paquetes=paquetes, title="Agendar Cita")

        # ── 2. Verificar si ya existe una cita activa en esa fecha+hora ──
        conflicto = Cita.query.filter(
            Cita.fecha == fecha,
            Cita.hora  == hora,
            Cita.estado.in_(["pendiente", "confirmada"]),
        ).first()

        if conflicto:
            flash(
                f"Ya existe una cita agendada el {fecha.strftime('%d/%m/%Y')} "
                f"a las {hora.strftime('%H:%M')}. "
                "Por favor elige otro horario.",
                "danger",
            )
            return render_template("agendar.html", form=form, paquetes=paquetes, title="Agendar Cita")

        # ── 3. Guardar cita ──
        cita = Cita(
            user_id=current_user.id,
            paquete_id=form.paquete_id.data,
            fecha=fecha,
            hora=hora,
            direccion=form.direccion.data.strip(),
            marca_auto=form.marca_auto.data.strip(),
            modelo_auto=form.modelo_auto.data.strip(),
            color_auto=form.color_auto.data.strip(),
            notas=form.notas.data.strip() if form.notas.data else None,
        )
        db.session.add(cita)
        db.session.commit()
        flash("Cita agendada con exito. Te contactaremos para confirmar.", "success")
        return redirect(url_for("usuario.dashboard"))

    return render_template("agendar.html", form=form, paquetes=paquetes, title="Agendar Cita")


# ── API publica: horas ocupadas para una fecha (usada por el JS del formulario) ──
@usuario_bp.route("/api/horas-ocupadas")
def horas_ocupadas_cliente():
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


@usuario_bp.route("/cancelar_cita/<int:cita_id>", methods=["POST"])
@login_required
def cancelar_cita(cita_id):
    cita = Cita.query.get_or_404(cita_id)
    if cita.user_id != current_user.id:
        flash("No tienes permiso para cancelar esta cita.", "danger")
        return redirect(url_for("usuario.dashboard"))
    cita.estado = "cancelada"
    db.session.commit()
    flash("Cita cancelada.", "info")
    return redirect(url_for("usuario.dashboard"))

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models.models import User
from forms.forms import LoginForm, RegisterForm

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("usuario.dashboard") if not current_user.is_admin() else url_for("admin.dashboard"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash(f"¡Bienvenido, {user.nombre}! 🎉", "success")
            next_page = request.args.get("next")
            if user.is_admin():
                return redirect(next_page or url_for("admin.dashboard"))
            return redirect(next_page or url_for("usuario.dashboard"))
        else:
            flash("Correo o contraseña incorrectos.", "danger")

    return render_template("login.html", form=form, title="Iniciar Sesión")


@auth_bp.route("/registro", methods=["GET", "POST"])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for("usuario.dashboard"))

    form = RegisterForm()
    if form.validate_on_submit():
        user = User(
            nombre=form.nombre.data.strip(),
            edad=form.edad.data,
            email=form.email.data.lower().strip(),
            telefono=form.telefono.data.strip(),
            rol="cliente",
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("¡Registro exitoso! Ya puedes iniciar sesión.", "success")
        return redirect(url_for("auth.login"))

    return render_template("registro.html", form=form, title="Crear cuenta")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("main.index"))

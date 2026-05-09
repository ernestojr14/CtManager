from flask_wtf import FlaskForm
from wtforms import (StringField, PasswordField, IntegerField, SelectField,
                     DateField, TimeField, TextAreaField, SubmitField, FloatField)
from wtforms.validators import DataRequired, Email, Length, NumberRange, EqualTo, ValidationError, Optional
from models.models import User


# ────────────────────────────────────────────────────────────────
# Auth forms
# ────────────────────────────────────────────────────────────────

class RegisterForm(FlaskForm):
    nombre = StringField("Nombre completo", validators=[DataRequired(), Length(min=2, max=100)])
    edad = IntegerField("Edad", validators=[DataRequired(), NumberRange(min=16, max=100)])
    email = StringField("Correo electronico", validators=[DataRequired(), Email()])
    telefono = StringField("Telefono", validators=[DataRequired(), Length(min=10, max=20)])
    password = PasswordField("Contrasena", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirmar contrasena", validators=[DataRequired(), EqualTo("password", message="Las contrasenas no coinciden")])
    submit = SubmitField("Registrarme")

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError("Ese correo ya esta registrado. Usa uno diferente.")


class LoginForm(FlaskForm):
    email = StringField("Correo electronico", validators=[DataRequired(), Email()])
    password = PasswordField("Contrasena", validators=[DataRequired()])
    submit = SubmitField("Iniciar sesion")


# ────────────────────────────────────────────────────────────────
# Appointment form
# ────────────────────────────────────────────────────────────────

class CitaForm(FlaskForm):
    paquete_id = SelectField("Paquete de servicio", coerce=int, validators=[DataRequired()])
    fecha = DateField("Fecha de la cita", validators=[DataRequired()])
    hora = TimeField("Hora de la cita", validators=[DataRequired()])
    direccion = StringField("Direccion del servicio", validators=[DataRequired(), Length(max=255)])
    marca_auto = StringField("Marca del auto", validators=[DataRequired(), Length(max=80)])
    modelo_auto = StringField("Modelo del auto", validators=[DataRequired(), Length(max=80)])
    color_auto = StringField("Color del auto", validators=[DataRequired(), Length(max=50)])
    notas = TextAreaField("Notas adicionales (opcional)", validators=[Length(max=500)])
    submit = SubmitField("Agendar cita")


# ────────────────────────────────────────────────────────────────
# Inventory form
# ────────────────────────────────────────────────────────────────

CATEGORIAS = [
    ("Shampoo", "Shampoo"),
    ("Cera y Sellador", "Cera y Sellador"),
    ("Desengrasante", "Desengrasante"),
    ("Detallado Interior", "Detallado Interior"),
    ("Microfibras y Esponjas", "Microfibras y Esponjas"),
    ("Herramientas", "Herramientas"),
    ("Quimicos Especiales", "Quimicos Especiales"),
    ("Consumibles", "Consumibles"),
    ("Otro", "Otro"),
]

UNIDADES = [
    ("litros", "Litros"),
    ("mililitros", "Mililitros"),
    ("kg", "Kilogramos"),
    ("gramos", "Gramos"),
    ("piezas", "Piezas"),
    ("pares", "Pares"),
    ("rollos", "Rollos"),
    ("metros", "Metros"),
]


class ProductoForm(FlaskForm):
    nombre = StringField("Nombre del producto", validators=[DataRequired(), Length(max=120)])
    categoria = SelectField("Categoria", choices=CATEGORIAS, validators=[DataRequired()])
    descripcion = TextAreaField("Descripcion", validators=[Optional(), Length(max=300)])
    cantidad = FloatField("Cantidad en stock", validators=[DataRequired(), NumberRange(min=0)])
    unidad = SelectField("Unidad", choices=UNIDADES, validators=[DataRequired()])
    stock_minimo = FloatField("Stock minimo (alerta)", validators=[DataRequired(), NumberRange(min=0)])
    precio_unitario = FloatField("Precio unitario ($)", validators=[DataRequired(), NumberRange(min=0)])
    proveedor = StringField("Proveedor (opcional)", validators=[Optional(), Length(max=120)])
    submit = SubmitField("Guardar producto")


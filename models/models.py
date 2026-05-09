from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
import datetime


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    rol = db.Column(db.String(10), default="cliente")  # 'cliente' or 'admin'
    fecha_registro = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    citas = db.relationship("Cita", backref="cliente", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.rol == "admin"

    def __repr__(self):
        return f"<User {self.email}>"


class Paquete(db.Model):
    __tablename__ = "paquetes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    precio = db.Column(db.Float, nullable=False)
    duracion = db.Column(db.String(50), nullable=False)
    icono = db.Column(db.String(50), default="bi-stars")

    citas = db.relationship("Cita", backref="paquete", lazy=True)

    def __repr__(self):
        return f"<Paquete {self.nombre}>"


class Cita(db.Model):
    __tablename__ = "citas"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    paquete_id = db.Column(db.Integer, db.ForeignKey("paquetes.id"), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    direccion = db.Column(db.String(255), nullable=False)
    marca_auto = db.Column(db.String(80), nullable=False)
    modelo_auto = db.Column(db.String(80), nullable=False)
    color_auto = db.Column(db.String(50), nullable=False)
    estado = db.Column(db.String(20), default="pendiente")  # pendiente, confirmada, completada, cancelada
    notas = db.Column(db.Text, nullable=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def __repr__(self):
        return f"<Cita {self.id} - {self.fecha}>"


class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    categoria = db.Column(db.String(60), nullable=False)       # Shampoo, Cera, Herramientas, etc.
    descripcion = db.Column(db.Text, nullable=True)
    cantidad = db.Column(db.Float, nullable=False, default=0)
    unidad = db.Column(db.String(30), nullable=False)          # litros, piezas, kg, ml...
    stock_minimo = db.Column(db.Float, nullable=False, default=1)
    precio_unitario = db.Column(db.Float, nullable=False, default=0)
    proveedor = db.Column(db.String(120), nullable=True)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.datetime.utcnow,
                                    onupdate=datetime.datetime.utcnow)

    @property
    def stock_bajo(self):
        return self.cantidad <= self.stock_minimo

    def __repr__(self):
        return f"<Producto {self.nombre}>"

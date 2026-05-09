from flask import Blueprint, render_template
from models.models import Paquete

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    paquetes = Paquete.query.all()
    return render_template("index.html", paquetes=paquetes, title="Ct Detailing — Lavado a domicilio premium")

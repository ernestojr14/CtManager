# Stub para integración de pagos con Stripe
from flask import Blueprint

pagos_bp = Blueprint("pagos", __name__, url_prefix="/pagos")

@pagos_bp.route("/checkout")
def checkout():
    pass

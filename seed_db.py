"""
Script de inicialización de la base de datos.
Ejecutar UNA VEZ antes de correr la aplicación:
    python seed_db.py
"""

from app import app
from extensions import db
from models.models import User, Paquete, Cita


PAQUETES = [
    {
        "nombre": "Lavado Básico",
        "descripcion": "Lavado exterior completo con espuma activa, enjuague y secado manual. Incluye limpieza de llantas y ventanas.",
        "precio": 150.00,
        "duracion": "45 min",
        "icono": "bi-droplet",
    },
    {
        "nombre": "Lavado Interior",
        "descripcion": "Aspirado completo del habitáculo, limpieza de tablero, asientos y alfombras. Aromatizante incluido.",
        "precio": 200.00,
        "duracion": "60 min",
        "icono": "bi-house-door",
    },
    {
        "nombre": "Lavado Full (Int + Ext)",
        "descripcion": "Combinación completa de lavado exterior e interior. El paquete más popular para mantener tu auto impecable.",
        "precio": 320.00,
        "duracion": "90 min",
        "icono": "bi-stars",
    },
    {
        "nombre": "Detallado Profundo",
        "descripcion": "Lavado full + pulido de pintura, encerado a mano, limpieza de motor, descontaminación de pintura y protección UV.",
        "precio": 800.00,
        "duracion": "3-4 horas",
        "icono": "bi-gem",
    },
    {
        "nombre": "Ceramic Coating",
        "descripcion": "Aplicación de recubrimiento cerámico profesional de larga duración. Protección máxima contra rayos UV, lluvia ácida y rayaduras.",
        "precio": 2500.00,
        "duracion": "6-8 horas",
        "icono": "bi-shield-shaded",
    },
    {
        "nombre": "Detallado Express",
        "descripcion": "Limpieza rápida exterior con cera express, limpieza de interiores y eliminación de malos olores. Ideal para el día a día.",
        "precio": 250.00,
        "duracion": "30 min",
        "icono": "bi-lightning-charge",
    },
    {
        "nombre": "Restauración de Faros",
        "descripcion": "Pulido y restauración de faros opacos o amarillentos. Devuelve la transparencia original y mejora la visibilidad nocturna.",
        "precio": 350.00,
        "duracion": "1 hora",
        "icono": "bi-brightness-high",
    },
    {
        "nombre": "Pack Novio",
        "descripcion": "Lavado exterior + interior + perfumado especial + detalles de regalo sorpresa. ¡El favorito de las ocasiones especiales!",
        "precio": 450.00,
        "duracion": "2 horas",
        "icono": "bi-heart",
    },
]


def seed():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Create admin user
        admin = User(
            nombre="Administrador CT",
            edad=25,
            email="admin@ctdetailing.com",
            telefono="8110000000",
            rol="admin",
        )
        admin.set_password("admin1234")
        db.session.add(admin)

        # Create demo client
        cliente = User(
            nombre="Carlos Demo",
            edad=28,
            email="cliente@demo.com",
            telefono="8121111111",
            rol="cliente",
        )
        cliente.set_password("cliente1234")
        db.session.add(cliente)

        # Create packages
        for p_data in PAQUETES:
            paquete = Paquete(**p_data)
            db.session.add(paquete)

        db.session.commit()
        print("[OK] Base de datos inicializada con exito.")
        print("[Admin]   admin@ctdetailing.com  /  admin1234")
        print("[Cliente] cliente@demo.com        /  cliente1234")


if __name__ == "__main__":
    seed()

import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# ── Supabase / PostgreSQL ──────────────────────────────────────
# Pon tu contraseña de Supabase aquí, o en la variable de entorno DATABASE_URL
SUPABASE_PASSWORD = os.environ.get("SUPABASE_PASSWORD", "CtDetailing_123")
SUPABASE_HOST     = "db.tftpqaoquxcpcxyhluup.supabase.co"
SUPABASE_DB       = "postgres"
SUPABASE_USER     = "postgres"
SUPABASE_PORT     = "5432"

SUPABASE_URL = (
    f"postgresql+psycopg2://{SUPABASE_USER}:{SUPABASE_PASSWORD}"
    f"@{SUPABASE_HOST}:{SUPABASE_PORT}/{SUPABASE_DB}"
)


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "ctdetailing-super-secret-key-2024")

    # Usar DATABASE_URL de entorno si existe, si no usar Supabase
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", SUPABASE_URL)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True
    # Necesario para conexiones PostgreSQL en Supabase (SSL requerido)
    SQLALCHEMY_ENGINE_OPTIONS = {
        "connect_args": {"sslmode": "require"},
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }

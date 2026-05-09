# CtManager - Sistema de Gestión para Ct Detailing

## Resumen Ejecutivo

**Descripción:**
CtManager es un sistema integral de gestión web diseñado específicamente para "Ct Detailing", una empresa dedicada al lavado y detallado de autos a domicilio en Monterrey. La plataforma cuenta con una interfaz moderna y atractiva ("corridos tumbados" style) para facilitar tanto la captación de citas de clientes como el control operativo.

**Problema identificado:**
El proceso manual de agendar citas de lavado a domicilio a través de mensajes o llamadas genera conflictos de horarios, pérdida de información de los vehículos de los clientes, y falta de control sobre el inventario de insumos utilizados en los servicios. Además, los clientes no tienen una forma autónoma y visual para conocer los paquetes y agendar según la disponibilidad.

**Solución:**
Desarrollo de una aplicación web centralizada con dos paneles distintos:
1. **Panel de Cliente:** Permite a los usuarios registrarse, explorar paquetes de detallado automotriz, agendar citas con validación de disponibilidad en tiempo real, y gestionar sus reservas.
2. **Panel de Administrador:** Proporciona un control total sobre las operaciones, incluyendo la visualización y gestión del estado de las citas, un directorio de clientes registrados, y un sistema de control de inventario de insumos (shampoos, ceras, etc.) con alertas automatizadas de stock bajo.

**Arquitectura:**
La solución está construida bajo una arquitectura Monolítica basada en el patrón Modelo-Vista-Controlador (MVC), utilizando Python y Flask en el backend, Jinja2 y Bootstrap 5 para el renderizado del frontend, y conectada a una base de datos PostgreSQL alojada en la nube (Supabase).

---

## Tabla de Contenidos

- [Requerimientos](#requerimientos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
  - [Referencia para Usuario Final](#sección-de-referencia-para-usuario-final)
  - [Referencia para Administrador](#sección-de-referencia-para-usuario-administrador)
- [Contribución](#contribución)
- [Roadmap](#roadmap)

---

## Requerimientos

**Servidores y Entorno:**
- Python 3.9 o superior.
- Servidor de base de datos PostgreSQL (local o nube como Supabase).
- Servidor web WSGI (ej. Gunicorn) para entornos de producción.

**Paquetes adicionales (Dependencias de Python):**
- Flask (v3.0.3) - Framework web.
- Flask-SQLAlchemy (v3.1.1) - ORM para la base de datos.
- Flask-Login (v0.6.3) - Gestión de sesiones y autenticación.
- Flask-WTF (v1.2.1) & WTForms - Creación y validación de formularios y protección CSRF.
- psycopg2-binary (v2.9.9) - Adaptador de base de datos PostgreSQL.
- Otras dependencias menores listadas en `requirements.txt`.

---

## Instalación

### ¿Cómo instalar el ambiente de desarrollo?

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU-USUARIO/CtManager.git
   cd CtManager
   ```

2. **Crear y activar entorno virtual:**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Inicializar Base de Datos:**
   ```bash
   python seed_db.py
   ```
   *(Asegúrate de haber configurado previamente el archivo `config.py` con tus credenciales).*

5. **Ejecutar servidor local:**
   ```bash
   python app.py
   ```
   El servidor estará disponible en `http://127.0.0.1:5000/`.

### ¿Cómo ejecutar pruebas manualmente?
Para probar el flujo completo:
1. Navega a `http://127.0.0.1:5000/`.
2. Regístrate como un nuevo cliente.
3. Intenta agendar una cita verificando que los horarios superpuestos bloqueen el registro.
4. Inicia sesión con la cuenta de administrador (`admin@ctdetailing.com` / `admin1234`) y verifica el cambio de estado de la cita generada.
5. Agrega un producto de prueba en el panel de inventario y reduce su stock para comprobar la alerta visual.

### ¿Cómo implementar la solución en producción? (Nube - Render/Heroku)
1. Conecta el repositorio de GitHub a tu plataforma PaaS (Render, Heroku, Railway).
2. Configura el comando de inicio (Start Command):
   ```bash
   gunicorn app:app
   ```
3. Configura las variables de entorno necesarias (ver sección de Configuración).
4. Realiza el despliegue automático al hacer push a la rama `main`.

---

## Configuración

### Configuración del producto (Archivos)
La configuración central del proyecto se encuentra en `config.py`. Aquí se definen los parámetros de conexión a PostgreSQL y de seguridad web.

### Configuración de los requerimientos (Variables de Entorno)
Para producción, se deben configurar las siguientes variables de entorno en el servidor:
- `SECRET_KEY`: Llave criptográfica secreta para las sesiones de Flask.
- `DATABASE_URL`: URI de conexión directa a PostgreSQL (ej. `postgresql+psycopg2://user:password@host:port/dbname`).
- `SUPABASE_PASSWORD`: (Opcional si usas el URI completo) Contraseña de la BD de Supabase.

---

## Uso

### Sección de referencia para usuario final
El cliente debe acceder a la plataforma y seguir estos pasos:
1. **Crear cuenta:** En la opción "Registrarse", ingresando sus datos de contacto y vehículo de manera inicial.
2. **Explorar servicios:** Revisar los 8 paquetes de detallado disponibles con sus respectivos precios y descripciones.
3. **Agendar cita:** Ir a "Agendar", seleccionar el paquete, ingresar detalles del auto (marca, modelo, color), la dirección a domicilio y elegir una fecha/hora (el sistema prevendrá colisiones de horario).
4. **Seguimiento:** En la sección "Mi Panel", el cliente podrá visualizar sus citas pasadas y el estado actual ("Pendiente", "Confirmada", "Completada", "Cancelada") de las futuras. También puede cancelar citas aún no confirmadas.

### Sección de referencia para usuario administrador
El personal operativo o administrador cuenta con un panel avanzado:
1. **Dashboard (KPIs):** Visualización rápida del total de clientes, citas completadas, citas pendientes y alertas urgentes de stock.
2. **Gestión de Citas:** Permite filtrar por estado (pendiente, completada, etc.) y avanzar el estado del servicio en un solo clic para notificar al flujo del sistema.
3. **Control de Inventario:** Catálogo de insumos clasificado por categorías (Shampoo, Ceras, Microfibras). Permite registrar cantidades, unidad de medida, proveedor y un **stock mínimo**. Si un producto cae por debajo de su stock mínimo, el sistema arrojará alertas parpadeantes en color rojo.
4. **Base de Usuarios:** Directorio con la información de contacto de todos los clientes para facilitar comunicaciones.

---

## Contribución

### Guía de contribución para usuarios
¡Agradecemos tu interés en mejorar CtManager! Sigue este flujo de trabajo para enviar tus mejoras:

1. **Clonar el repositorio:** (Si no lo has hecho aún)
   `git clone https://github.com/TU-USUARIO/CtManager.git`
2. **Crear un nuevo branch (rama):**
   Crea una rama descriptiva a partir de `main` para tu feature o corrección.
   `git checkout -b feature/nueva-funcionalidad`
3. **Realizar cambios y hacer commits:**
   Escribe mensajes de commit claros y en tiempo presente.
   `git add .`
   `git commit -m "Agrega filtrado por fecha en panel de citas"`
4. **Enviar el pull request (PR):**
   Sube tu rama al repositorio remoto.
   `git push origin feature/nueva-funcionalidad`
   Dirígete a GitHub y abre un nuevo Pull Request hacia la rama `main`.
5. **Esperar a hacer el merge:**
   Un administrador revisará tu código. Puede que solicite cambios. Una vez aprobado, tu código será integrado a la rama principal.

---

## Roadmap

Requerimientos y funcionalidades planificadas para un futuro:
- [ ] **Integración de Pasarela de Pagos:** Permitir pagos con tarjeta (Stripe/PayPal) al momento de agendar la cita.
- [ ] **Notificaciones por Email/WhatsApp:** Avisos automáticos de confirmación y recordatorio de citas a los clientes.
- [ ] **Asignación de Trabajadores:** Posibilidad de tener múltiples "Detailers" y asignar citas específicas a cada empleado de forma independiente.
- [ ] **Historial Médico del Auto:** Registro fotográfico "Antes y Después" ligado a cada cita completada.
- [ ] **Sistema de Fidelidad:** Puntos acumulables o descuentos para clientes frecuentes.

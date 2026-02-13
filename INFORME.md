# Informe del Proyecto: Tabla de Contacto E/R y Reporteador de Clima (API)

**Estudiante:** [Nombre del Estudiante]  
**Asignatura:** [Nombre de la Asignatura]  
**Fecha:** [Fecha Actual]

---

## Introducción

Este proyecto consiste en el desarrollo de una aplicación web utilizando Python y Flask que integra dos funcionalidades principales:
1.  Un formulario de contacto que almacena los datos en una base de datos, envía una notificación por correo electrónico y sube la información a un servidor FTP.
2.  Un módulo de reporte de clima que consume una API externa para mostrar las condiciones meteorológicas actuales de una ciudad específica.

## Desarrollo del Proyecto

### Paso 1: Tabla de Contacto E/R

#### Descripción del Trabajo
Se creó una tabla en la base de datos llamada `Contacto` utilizando SQLAlchemy como ORM. Esta tabla contiene los campos `id`, `nombre`, `email`, `mensaje` y `created_at`.

La interfaz de usuario se diseñó con un enfoque moderno y elegante, utilizando CSS personalizado con efectos de "glassmorphism" y degradados suaves. El formulario valida los campos requeridos antes del envío.

#### Implementación Técnica
-   **Base de Datos**: Se utilizó PostgreSQL (o SQLite por defecto) para almacenar los registros.
-   **Backend**: Flask maneja las peticiones POST en la ruta `/contacto`.
-   **Notificaciones**: Se implementó el envío de correos mediante `smtplib`.
-   **FTP**: Se integró el módulo `ftplib` de Python para subir un archivo JSON con los datos del contacto a un servidor FTP configurado.

#### Capturas de Pantalla (Paso 1)
*(Inserte aquí una captura del formulario de contacto lleno y el mensaje de éxito)*

![Formulario de Contacto](ruta/a/captura_formulario.png)

### Paso 2: Reporteador de Clima (API)

#### Descripción del Trabajo
Se añadió una nueva sección en el dashboard principal para el reporte del clima. Al hacer clic en el botón "Ver Clima Actual", la aplicación consulta el backend, el cual a su vez hace una petición a la API de OpenWeatherMap (o Open-Meteo como respaldo).

#### Implementación Técnica
-   **API Externa**: Se utiliza `requests` para consultar OpenWeatherMap.
-   **Frontend**: JavaScript asíncrono (`fetch`) para actualizar la interfaz sin recargar la página.
-   **Diseño**: Se destaca la sección con un diseño visual atractivo y una tipografía clara.

#### Capturas de Pantalla (Paso 2)
*(Inserte aquí una captura del módulo de clima mostrando los datos)*

![Reporte de Clima](ruta/a/captura_clima.png)

---

## Conclusión

El proyecto cumple con todos los requerimientos planteados. La integración de servicios externos como SMTP, FTP y APIs RESTful demuestra la versatilidad de Python y Flask para construir aplicaciones web robustas y modernas. El diseño de la interfaz prioriza la experiencia del usuario, ofreciendo una navegación fluida y feedback inmediato.

## Instrucciones de Ejecución

1.  **Clonar el repositorio** o descomprimir el código fuente.
2.  **Configurar variables de entorno** en un archivo `.env`:
    ```
    FLASK_APP=app/app.py
    FLASK_ENV=development
    DATABASE_URL=sqlite:///contacto.db
    SMTP_HOST=smtp.gmail.com
    SMTP_USER=tu_correo@gmail.com
    SMTP_PASS=tu_password
    FTP_HOST=ftp.servidor.com
    FTP_USER=usuario
    FTP_PASS=password
    ```
3.  **Instalar dependencias**: `pip install -r requirements.txt`
4.  **Ejecutar la aplicación**: `python app/app.py`
5.  **Acceder desde el navegador**: `http://localhost:5000`


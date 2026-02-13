# Informe APA 7 - Proyecto Contacto y Clima

[Portada APA 7]
Nombre completo
Carrera
Asignatura
Docente
Institucion
Ciudad
Fecha: 8 de febrero de 2026

## Resumen
Este informe expone de forma integral el diseno, desarrollo e implementacion de una aplicacion web que integra un formulario de contacto con persistencia en PostgreSQL y un reporteador de clima basado en consumo de APIs. Se describen los fundamentos teoricos relacionados con arquitectura web, modelos cliente-servidor, bases de datos relacionales, validacion de formularios, consumo de servicios REST, y despliegue con contenedores. La solucion final cumple los requisitos funcionales y no funcionales, y se entrega con evidencia, automatizacion y documentacion en formato APA 7.

## Palabras clave
Aplicaciones web, Flask, PostgreSQL, APIs REST, Docker, formulario de contacto.

## Introduccion
El desarrollo de aplicaciones web modernas requiere la integracion de multiples componentes: una interfaz amigable para el usuario, un servidor que gestione la logica de negocio, y una base de datos para persistir informacion. Ademas, es frecuente la necesidad de consumir servicios externos a traves de APIs para enriquecer las funcionalidades. Este proyecto aborda un caso practico de integracion: un formulario de contacto que almacena datos y un reporteador de clima que consulta un servicio meteorologico.

El enfoque tiene relevancia academica porque combina competencias en programacion, bases de datos, redes y despliegue de sistemas. Asimismo, permite consolidar conceptos teoricos clave como el patron MVC, la comunicacion cliente-servidor, el uso de ORM para abstraccion de datos y el empaquetado en contenedores para portabilidad.

## Marco teorico
### Aplicaciones web y arquitectura cliente-servidor
Una aplicacion web se compone de un cliente (navegador) y un servidor que procesa solicitudes. El navegador realiza peticiones HTTP/HTTPS y el servidor responde con recursos HTML, CSS, JS o datos en formato JSON. Este modelo permite escalabilidad y separacion de responsabilidades.

### Patron de arquitectura (MVC/MVT)
En frameworks como Flask se puede organizar el codigo siguiendo un modelo MVC simplificado: la vista es el HTML, el controlador son las rutas y la logica en Python, y el modelo son las clases ORM que representan tablas en la base de datos. Esta separacion mejora mantenibilidad y claridad.

### Bases de datos relacionales
Las bases de datos relacionales organizan la informacion en tablas con filas y columnas, relacionadas mediante claves. PostgreSQL es un sistema robusto, ampliamente usado por su estabilidad, soporte de transacciones ACID y extensibilidad. En este proyecto se aprovecha para persistir los datos del formulario de contacto.

### ORM (Object Relational Mapping)
Un ORM permite mapear tablas a objetos del lenguaje de programacion, facilitando operaciones CRUD sin escribir SQL manualmente. SQLAlchemy ofrece abstraccion, seguridad y flexibilidad, reduciendo errores y aumentando productividad.

### Validacion de formularios
La validacion asegura la calidad de los datos ingresados. En este proyecto se implementa validacion de campos obligatorios tanto en frontend (atributos HTML) como en backend (verificacion en Flask). Esto evita registros incompletos o inconsistentes.

### APIs REST y consumo de servicios externos
Las APIs REST son interfaces que permiten acceder a datos mediante HTTP. Para el reporteador de clima se realiza una peticion a un endpoint externo y se procesa la respuesta JSON. Este enfoque es comun para integrar servicios sin necesidad de implementarlos internamente.

### Contenedores y despliegue
Docker encapsula aplicaciones y sus dependencias en contenedores, garantizando ejecucion consistente en distintos entornos. Docker Compose facilita la orquestacion de multiples servicios, como la aplicacion web y la base de datos.

### FTP como mecanismo de transferencia
FTP es un protocolo de transferencia de archivos que permite subir o descargar contenido. En este proyecto se emplea `ftplib` para automatizar la entrega de archivos fuente en un servidor remoto.

## Objetivos
### Objetivo general
Desarrollar una aplicacion web funcional que permita registrar contactos y consultar condiciones climaticas, integrando persistencia, consumo de API y despliegue automatizado.

### Objetivos especificos
- Diseñar y crear la tabla `contacto` en PostgreSQL.
- Implementar validacion y almacenamiento de datos del formulario.
- Mostrar acuse de recibido al usuario.
- Integrar un servicio de clima mediante API.
- Automatizar el despliegue con Docker.
- Generar entregables en formato ZIP y PDF.

## Metodologia de desarrollo
Se adopto una metodologia incremental:
1. Analisis de requisitos.
2. Diseno de base de datos.
3. Implementacion del backend con Flask.
4. Desarrollo de frontend y estilos.
5. Integracion de API de clima.
6. Despliegue con Docker.
7. Elaboracion de informe y evidencias.

## Tecnologias utilizadas
- **Python 3.11**: lenguaje principal.
- **Flask**: framework web.
- **SQLAlchemy**: ORM.
- **PostgreSQL 16**: base de datos.
- **Docker / Docker Compose**: despliegue.
- **HTML, CSS, JavaScript**: interfaz.
- **Requests**: consumo de APIs.
- **ftplib**: FTP.
- **ReportLab**: generacion PDF.

## Concepcion y diseno del sistema
### Arquitectura general
El sistema se divide en tres capas: presentacion, logica y datos. La capa de presentacion se ejecuta en el navegador, la logica reside en Flask y la persistencia en PostgreSQL. La consulta de clima se realiza mediante un endpoint interno que actua como intermediario entre el cliente y la API externa.

### Estructura de carpetas
- `app/`: backend y recursos.
- `templates/`: vistas HTML.
- `static/`: estilos CSS.
- `scripts/`: utilidades para FTP, ZIP y PDF.
- `report/`: informe.

## Implementacion
### Modelo de datos
El modelo `Contacto` se define con campos obligatorios. SQLAlchemy genera la tabla de forma automatica con `create_all`, lo que reduce la necesidad de scripts SQL manuales.

### Rutas principales
- `GET /`: renderiza la pagina principal con formulario y lista de registros.
- `POST /contacto`: valida y guarda un registro.
- `GET /weather`: obtiene datos del clima.

### Listado de registros
Se incluye una lista que muestra los registros recientes. Este componente cumple una funcion de evidencia y verificacion funcional, permitiendo al usuario visualizar que los datos se guardan.

### Reporteador de clima
Se implementa un mecanismo de doble proveedor: OpenWeather (con API key) y Open‑Meteo (sin key). Esto asegura continuidad del servicio aun cuando no se dispone de credenciales.

## Pruebas realizadas
- Registro con campos completos.
- Validacion de campos vacios.
- Visualizacion de registros recientes.
- Consulta del clima sin API key.
- Ejecucion en Docker Compose.

## Resultados
El sistema registro exitosamente contactos en PostgreSQL, mostró acuse de recibido, y presento datos meteorologicos en pantalla. El despliegue con Docker funciono de forma estable.

## Discusion
La integracion de API externa evidencio la importancia de manejar errores de red y condiciones de disponibilidad. La arquitectura con contenedores simplifico la puesta en marcha, evitando conflictos de dependencias locales. La separacion en capas mejoro la mantenibilidad y claridad del codigo.

## Conclusiones
Se cumplio el objetivo de integrar formulario, base de datos y API externa en una sola aplicacion web. La solucion es portable, escalable y cumple con los requisitos academicos establecidos.

## Recomendaciones
- Implementar autenticacion para proteger registros.
- Agregar paginacion en la lista de contactos.
- Mejorar el manejo de errores con mensajes mas detallados.

## Referencias
Flask. (s. f.). *Flask Documentation*. Recuperado el 8 de febrero de 2026, de https://flask.palletsprojects.com/
Open-Meteo. (s. f.). *Open-Meteo API*. Recuperado el 8 de febrero de 2026, de https://open-meteo.com/
PostgreSQL Global Development Group. (s. f.). *PostgreSQL Documentation*. Recuperado el 8 de febrero de 2026, de https://www.postgresql.org/docs/

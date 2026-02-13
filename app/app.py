import os
from datetime import datetime
from typing import Optional

import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, flash, url_for
from sqlalchemy import Column, DateTime, Integer, String, Text, create_engine, select
from sqlalchemy.orm import declarative_base, sessionmaker
import smtplib
import ftplib
import json
import io
from email.message import EmailMessage

load_dotenv()

url_base_datos = os.getenv("DATABASE_URL", "sqlite:///contacto.db")
clave_api_clima = os.getenv("WEATHER_API_KEY", "")
ciudad_clima = os.getenv("WEATHER_CITY", "Quito")
unidades_clima = os.getenv("WEATHER_UNITS", "metric")
idioma_clima = os.getenv("WEATHER_LANG", "es")

smtp_host = os.getenv("SMTP_HOST", "")
smtp_puerto = int(os.getenv("SMTP_PORT", "587"))
smtp_usuario = os.getenv("SMTP_USER", "")
smtp_clave = os.getenv("SMTP_PASS", "")
smtp_desde = os.getenv("SMTP_FROM", smtp_usuario)
smtp_tls = os.getenv("SMTP_TLS", "true").lower() == "true"

ftp_host = os.getenv("FTP_HOST", "")
ftp_user = os.getenv("FTP_USER", "")
ftp_pass = os.getenv("FTP_PASS", "")

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret")

motor = create_engine(url_base_datos, echo=False, future=True)
SesionLocal = sessionmaker(bind=motor, autoflush=False, autocommit=False)
BaseModelo = declarative_base()


class Contacto(BaseModelo):
    __tablename__ = "contacto"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(120), nullable=False)
    email = Column(String(200), nullable=False)
    mensaje = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


def iniciar_db() -> None:
    BaseModelo.metadata.create_all(bind=motor)


def obtener_contactos_recientes(limite: int = 10):
    with SesionLocal() as db:
        consulta = select(Contacto).order_by(Contacto.created_at.desc()).limit(limite)
        return db.execute(consulta).scalars().all()


@app.get("/")
def pagina_inicio():
    contactos = obtener_contactos_recientes()
    return render_template("index.html", ciudad_clima=ciudad_clima, contactos=contactos)


@app.post("/contacto")
def guardar_contacto():
    nombre = request.form.get("nombre", "").strip()
    email = request.form.get("email", "").strip()
    mensaje = request.form.get("mensaje", "").strip()

    if not nombre or not email or not mensaje:
        flash("Todos los campos son obligatorios.")
        return redirect(url_for("pagina_inicio"))

    with SesionLocal() as db:
        contacto = Contacto(nombre=nombre, email=email, mensaje=mensaje)
        db.add(contacto)
        db.commit()

    enviar_acuse(email, nombre)
    subir_ftp(nombre, email, mensaje)
    flash("Gracias. Hemos recibido tu mensaje.")
    return redirect(url_for("pagina_inicio"))


@app.get("/weather")
def clima():
    if clave_api_clima:
        return clima_openweather()
    return clima_open_meteo()


def clima_openweather():
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": ciudad_clima,
        "appid": clave_api_clima,
        "units": unidades_clima,
        "lang": idioma_clima,
    }
    try:
        respuesta = requests.get(url, params=params, timeout=10)
        respuesta.raise_for_status()
        data = respuesta.json()
    except requests.RequestException:
        return jsonify({"error": "No se pudo obtener el clima"}), 502

    clima_actual = {
        "ciudad": data.get("name"),
        "temperatura": data.get("main", {}).get("temp"),
        "humedad": data.get("main", {}).get("humidity"),
        "descripcion": (data.get("weather") or [{}])[0].get("description"),
        "viento": data.get("wind", {}).get("speed"),
    }
    return jsonify(clima_actual)


def clima_open_meteo():
    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": ciudad_clima, "count": 1, "language": idioma_clima, "format": "json"},
            timeout=10,
        )
        geo.raise_for_status()
        geo_data = geo.json()
        resultados = geo_data.get("results") or []
        if not resultados:
            return jsonify({"error": "Ciudad no encontrada"}), 404
        ubicacion = resultados[0]
        lat = ubicacion.get("latitude")
        lon = ubicacion.get("longitude")

        forecast = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
                "timezone": "auto",
            },
            timeout=10,
        )
        forecast.raise_for_status()
        data = forecast.json()
    except requests.RequestException:
        return jsonify({"error": "No se pudo obtener el clima"}), 502

    actual = data.get("current", {})
    codigo = actual.get("weather_code")
    clima_actual = {
        "ciudad": ubicacion.get("name"),
        "temperatura": actual.get("temperature_2m"),
        "humedad": actual.get("relative_humidity_2m"),
        "descripcion": descripcion_codigo_clima(codigo),
        "viento": actual.get("wind_speed_10m"),
    }
    return jsonify(clima_actual)


def descripcion_codigo_clima(codigo: Optional[int]) -> str:
    tabla = {
        0: "Despejado",
        1: "Principalmente despejado",
        2: "Parcialmente nublado",
        3: "Nublado",
        45: "Niebla",
        48: "Niebla con escarcha",
        51: "Llovizna ligera",
        53: "Llovizna moderada",
        55: "Llovizna intensa",
        56: "Llovizna helada ligera",
        57: "Llovizna helada intensa",
        61: "Lluvia ligera",
        63: "Lluvia moderada",
        65: "Lluvia intensa",
        66: "Lluvia helada ligera",
        67: "Lluvia helada intensa",
        71: "Nieve ligera",
        73: "Nieve moderada",
        75: "Nieve intensa",
        77: "Granizo",
        80: "Chubascos ligeros",
        81: "Chubascos moderados",
        82: "Chubascos intensos",
        85: "Nevadas ligeras",
        86: "Nevadas intensas",
        95: "Tormenta",
        96: "Tormenta con granizo",
        99: "Tormenta con granizo fuerte",
    }
    if codigo is None:
        return "No disponible"
    return tabla.get(codigo, f"Codigo {codigo}")


def enviar_acuse(destinatario: str, nombre: str) -> Optional[str]:
    if not (smtp_host and smtp_usuario and smtp_clave and smtp_desde):
        return None

    mensaje = EmailMessage()
    mensaje["Subject"] = "Acuse de recibido"
    mensaje["From"] = smtp_desde
    mensaje["To"] = destinatario
    mensaje.set_content(
        f"Hola {nombre},\n\nHemos recibido tu mensaje y te responderemos pronto.\n\nSaludos."
    )

    try:
        with smtplib.SMTP(smtp_host, smtp_puerto, timeout=10) as servidor:
            if smtp_tls:
                servidor.starttls()
            servidor.login(smtp_usuario, smtp_clave)
            servidor.send_message(mensaje)
    except Exception:
        return None

    return "sent"


def subir_ftp(nombre: str, email: str, mensaje: str) -> None:
    """Sube el contacto a un servidor FTP."""
    if not (ftp_host and ftp_user and ftp_pass):
        return

    contenido = {
        "nombre": nombre,
        "email": email,
        "mensaje": mensaje,
        "fecha": datetime.utcnow().isoformat()
    }
    archivo_bytes = io.BytesIO(json.dumps(contenido, indent=2).encode('utf-8'))
    nombre_archivo = f"contacto_{int(datetime.now().timestamp())}.json"

    try:
        with ftplib.FTP(ftp_host) as ftp:
            ftp.login(user=ftp_user, passwd=ftp_pass)
            ftp.storbinary(f"STOR {nombre_archivo}", archivo_bytes)
    except Exception as e:
        print(f"Error FTP: {e}")


if __name__ == "__main__":
    iniciar_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
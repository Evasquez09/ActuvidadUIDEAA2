# Proyecto Contacto + Clima (Python + PostgreSQL)

## Requisitos
- Docker + Docker Compose

## Configuración
1. Copia `.env.example` a `.env` y completa `WEATHER_API_KEY`.
2. Opcional: configura SMTP y FTP.

## Ejecutar
```bash
docker compose up --build
```
Luego abre `http://localhost:5000`.

## FTP
Para subir los `.py` en un zip:
```bash
python scripts/ftp_upload.py
```

## Generar PDF
```bash
python scripts/generate_report.py
```
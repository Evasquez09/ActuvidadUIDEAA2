import os
import ftplib
from pathlib import Path
import zipfile

raiz_proyecto = Path(__file__).resolve().parents[1]

ftp_host = os.getenv("FTP_HOST", "")
ftp_usuario = os.getenv("FTP_USER", "")
ftp_clave = os.getenv("FTP_PASS", "")
ftp_puerto = int(os.getenv("FTP_PORT", "21"))
ftp_dir_remoto = os.getenv("FTP_REMOTE_DIR", "/")


def crear_zip(ruta_salida: Path) -> Path:
    archivos_py = list(raiz_proyecto.rglob("*.py"))
    with zipfile.ZipFile(ruta_salida, "w", zipfile.ZIP_DEFLATED) as zipf:
        for archivo in archivos_py:
            zipf.write(archivo, archivo.relative_to(raiz_proyecto))
    return ruta_salida


def subir_archivo(ruta_local: Path) -> None:
    if not (ftp_host and ftp_usuario and ftp_clave):
        raise SystemExit("Configura FTP_HOST, FTP_USER y FTP_PASS")

    with ftplib.FTP() as ftp:
        ftp.connect(ftp_host, ftp_puerto, timeout=10)
        ftp.login(ftp_usuario, ftp_clave)
        ftp.cwd(ftp_dir_remoto)
        with open(ruta_local, "rb") as archivo:
            ftp.storbinary(f"STOR {ruta_local.name}", archivo)


if __name__ == "__main__":
    ruta_zip = raiz_proyecto / "py_sources.zip"
    crear_zip(ruta_zip)
    subir_archivo(ruta_zip)
    print(f"Subido: {ruta_zip.name}")
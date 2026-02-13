from pathlib import Path
import zipfile

raiz_proyecto = Path(__file__).resolve().parents[1]


def main() -> None:
    ruta_zip = raiz_proyecto / "py_sources.zip"
    archivos_py = list(raiz_proyecto.rglob("*.py"))
    with zipfile.ZipFile(ruta_zip, "w", zipfile.ZIP_DEFLATED) as zipf:
        for archivo in archivos_py:
            zipf.write(archivo, archivo.relative_to(raiz_proyecto))
    print(f"Generado: {ruta_zip}")


if __name__ == "__main__":
    main()
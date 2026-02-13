from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

raiz = Path(__file__).resolve().parents[1]
reporte_md = raiz / "report" / "report.md"
reporte_pdf = raiz / "report" / "Informe_APA7.pdf"


def main() -> None:
    lineas = reporte_md.read_text(encoding="utf-8").splitlines()

    lienzo = canvas.Canvas(str(reporte_pdf), pagesize=letter)
    ancho, alto = letter

    margen_izq = 1 * inch
    margen_der = ancho - 1 * inch
    margen_sup = alto - 1 * inch
    margen_inf = 1 * inch

    lienzo.setFont("Times-Roman", 12)
    y = margen_sup
    alto_linea = 24  # doble espacio

    for linea in lineas:
        if y < margen_inf:
            lienzo.showPage()
            lienzo.setFont("Times-Roman", 12)
            y = margen_sup
        lienzo.drawString(margen_izq, y, linea)
        y -= alto_linea

    lienzo.save()
    print(f"Generado: {reporte_pdf}")


if __name__ == "__main__":
    main()
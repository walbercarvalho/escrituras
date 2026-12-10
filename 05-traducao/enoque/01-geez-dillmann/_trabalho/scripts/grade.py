# Grade de miniaturas de páginas de Dillmann, para comparar versões repetidas no PDF.
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
BASE = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf"
def grade(paginas, saida, cols=6, w=200):
    src = fitz.open(BASE)
    h = w * 763 / 600
    linhas = (len(paginas) + cols - 1) // cols
    out = fitz.open()
    pg = out.new_page(width=cols * w, height=linhas * (h + 12))
    for k, n in enumerate(paginas):
        x = (k % cols) * w
        y = (k // cols) * (h + 12)
        pg.show_pdf_page(fitz.Rect(x, y + 12, x + w, y + 12 + h), src, n - 1)
        pg.insert_text((x + 4, y + 10), "PDF %d" % n, fontsize=9, color=(0.8, 0, 0))
    pg.get_pixmap(matrix=fitz.Matrix(1, 1)).save(saida)
if __name__ == "__main__":
    grade([int(a) for a in sys.argv[2:]], sys.argv[1])

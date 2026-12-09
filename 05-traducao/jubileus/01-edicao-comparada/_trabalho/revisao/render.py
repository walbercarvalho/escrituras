import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
pdf = fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf")
outdir = sys.argv[1]
for p in sys.argv[2:]:
    pg = pdf[int(p) - 1]
    r = pg.rect
    for k, clip in enumerate([fitz.Rect(r.x0, r.y0, r.x0 + r.width / 2, r.y1), fitz.Rect(r.x0 + r.width / 2, r.y0, r.x1, r.y1)]):
        pg.get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=clip).save(f"{outdir}/leslau-PDF{p}-{'ab'[k]}.png")

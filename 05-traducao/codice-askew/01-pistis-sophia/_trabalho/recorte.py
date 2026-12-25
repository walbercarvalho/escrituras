# Recorta e amplia linhas de uma pagina do PDF da Brill para conferir letras (F37).
# Uso: python recorte.py PDFPAG y0 y1 saida.png   (y em fracao da altura da pagina, 0 a 1)
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
d = pymupdf.open(r"C:/Claude/Projetos/Escrituras/01-fontes/copta-outros/Pistis Sophia.pdf")
pg = d[int(sys.argv[1]) - 1]
r = pg.rect
clip = pymupdf.Rect(r.x0, r.y0 + r.height * float(sys.argv[2]), r.x1, r.y0 + r.height * float(sys.argv[3]))
pg.get_pixmap(dpi=400, clip=clip).save(sys.argv[4])

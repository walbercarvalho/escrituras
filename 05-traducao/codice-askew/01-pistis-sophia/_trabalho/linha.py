# Amplia a 400 dpi as linhas L1 a L2 de uma pagina copta da Brill (linhas de Schmidt, contadas do alto).
# Uso: python -I linha.py PDFPAG L1 L2  -> img/ln-pNNN-lL1-L2.png ; L1 = 0 corta o aparato do pe.
# Geometria medida nas paginas PDF 28 a 38: centro da linha n = 0,108 + (n - 1) x 0,0273 da altura.
import sys, os
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
AQUI = os.path.dirname(os.path.abspath(__file__))
d = pymupdf.open(r"C:/Claude/Projetos/Escrituras/01-fontes/copta-outros/Pistis Sophia.pdf")
p, l1, l2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
pg = d[p - 1]; r = pg.rect
if l1 == 0:
    y0, y1 = 0.775, 0.90
else:
    y0 = 0.108 + (l1 - 1) * 0.0273 - 0.019
    y1 = 0.108 + (l2 - 1) * 0.0273 + 0.017
clip = pymupdf.Rect(r.x0, r.y0 + r.height * y0, r.x1, r.y0 + r.height * y1)
pg.get_pixmap(dpi=400, clip=clip).save(os.path.join(AQUI, "img", "ln-p%03d-l%02d-%02d.png" % (p, l1, l2)))

# Corta cada pagina copta da Brill em faixas ampliadas, para ler palavra por palavra (passo 4 do metodo).
# Uso: python -I faixas.py PDFPAG [PDFPAG ...]  -> img/fx-pNNN-a.png (linhas do alto), -b, -c, -d (aparato)
import sys, os
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
AQUI = os.path.dirname(os.path.abspath(__file__))
d = pymupdf.open(r"C:/Claude/Projetos/Escrituras/01-fontes/copta-outros/Pistis Sophia.pdf")
FX = [("a", 0.05, 0.32), ("b", 0.30, 0.57), ("c", 0.55, 0.80), ("d", 0.78, 0.93)]
for p in sys.argv[1:]:
    pg = d[int(p) - 1]; r = pg.rect
    for nome, y0, y1 in FX:
        clip = pymupdf.Rect(r.x0, r.y0 + r.height * y0, r.x1, r.y0 + r.height * y1)
        pg.get_pixmap(dpi=280, clip=clip).save(os.path.join(AQUI, "img", "fx-p%03d-%s.png" % (int(p), nome)))
print(len(sys.argv) - 1, "paginas em faixas")

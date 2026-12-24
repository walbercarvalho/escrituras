# Renderiza paginas inteiras da Brill (Pistis Sophia.pdf) para a conferencia em imagem.
# Uso: python -I pagina.py DPI PDFPAG [PDFPAG ...]  -> img/brill-pNNN.png
import sys, os
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
AQUI = os.path.dirname(os.path.abspath(__file__))
d = pymupdf.open(r"C:/Claude/Projetos/Escrituras/01-fontes/copta-outros/Pistis Sophia.pdf")
for p in sys.argv[2:]:
    d[int(p) - 1].get_pixmap(dpi=int(sys.argv[1])).save(os.path.join(AQUI, "img", "brill-p%03d.png" % int(p)))
print(len(sys.argv) - 2, "paginas")

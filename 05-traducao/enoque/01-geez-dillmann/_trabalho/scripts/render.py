# Renderiza uma página (ou recorte) de um PDF de 01-fontes/geez-enoque em PNG.
# Uso: python -I render.py dillmann|charles PAGINA_PDF [zoom] [x0 y0 x1 y1 em fração]
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
BASE = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/"
PDF = {"dillmann": "Dillmann 1851 - Liber Henoch aethiopice.pdf",
       "charles": "Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf"}
OUT = r"C:/Claude/Projetos/Escrituras/05-traducao/enoque/01-geez-dillmann/_trabalho/img/"
qual, pag = sys.argv[1], int(sys.argv[2])
zoom = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
doc = fitz.open(BASE + PDF[qual])
p = doc[pag - 1]
r = p.rect
clip = None
if len(sys.argv) > 7:
    a, b, c, d = map(float, sys.argv[4:8])
    clip = fitz.Rect(r.x0 + a * r.width, r.y0 + b * r.height, r.x0 + c * r.width, r.y0 + d * r.height)
pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
nome = f"{OUT}{qual}-{pag:03d}" + ("" if clip is None else "-" + "-".join(sys.argv[4:8])) + f"-z{zoom}.png"
pix.save(nome)
print(nome, pix.width, pix.height)

# Corta uma página de Dillmann 1851 em faixas horizontais ampliadas, para a conferência palavra por palavra.
# Uso: python -I faixas.py PAGINA_PDF [n_faixas] [zoom] [y0] [y1]   (y em fração da altura)
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
PDF = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf"
OUT = r"C:/Claude/Projetos/Escrituras/05-traducao/enoque/01-geez-dillmann/_trabalho/img/"
pag = int(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
zoom = float(sys.argv[3]) if len(sys.argv) > 3 else 3.5
y0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.10; y1 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.88
import json, os
G = {x["pag"]: x for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paginas.json"), encoding="utf-8"))}
p = fitz.open(PDF)[pag - 1]; r = p.rect
c0, c1 = G[pag]["col"]; cx0 = (c0 - 150) / 4; cx1 = (c1 + 40) / 4
h = (y1 - y0) / n
for i in range(n):
    a = y0 + i * h - 0.008; b = y0 + (i + 1) * h + 0.008
    clip = fitz.Rect(cx0, r.y0 + a * r.height, cx1, r.y0 + b * r.height)
    pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
    nome = f"{OUT}fx-{pag:03d}-{i+1}.png"; pix.save(nome); print(nome, pix.width, pix.height)

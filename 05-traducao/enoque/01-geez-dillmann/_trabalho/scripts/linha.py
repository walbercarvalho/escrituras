# Recortes ampliados de linhas de Dillmann 1851 pelas linhas medidas em paginas.json (zoom 4 em pixels).
# Uso: python -I linha.py SAIDA PAG:L[:a:b[:zoom]] ...   L = linha (1 = primeira do corpo, sem o cabeçalho da página),
# a..b = trecho da largura da coluna (0..1). Sem a:b, a linha inteira em duas metades.
import sys, json, os
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
PG = {x["pag"]: x for x in json.load(open(os.path.join(AQUI, "..", "paginas.json"), encoding="utf-8"))}
doc = fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf")
out = sys.argv[1]; partes = []
def corta(pag, L, a, b, z):
    g = PG[pag]; ln = g["linhas"][L]; (c0, c1) = g["col"]
    y0, y1 = ln["y"][0] / 4 - 4, ln["y"][1] / 4 + 4
    x0 = (c0 - 140) / 4 + a * (c1 - c0 + 140) / 4; x1 = (c0 - 140) / 4 + b * (c1 - c0 + 140) / 4
    p = doc[pag - 1]
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(x0, y0, x1, y1), colorspace=fitz.csGRAY)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
for spec in sys.argv[2:]:
    c = spec.split(":"); pag, L = int(c[0]), int(c[1])
    if len(c) >= 4:
        trechos = [(float(c[2]), float(c[3]))]; z = float(c[4]) if len(c) > 4 else 7
    else:
        trechos = [(0, 0.52), (0.48, 1)]; z = 4.2
    for a, b in trechos:
        partes += [corta(pag, L, a, b, z), np.zeros((5, 10), np.uint8)]
w = max(p.shape[1] for p in partes)
img = np.vstack([np.pad(p, ((0, 0), (0, w - p.shape[1])), constant_values=(0 if p.shape[0] == 5 else 255)) for p in partes])
fitz.Pixmap(fitz.csGRAY, img.shape[1], img.shape[0], img.tobytes(), False).save(out); print(out, img.shape)

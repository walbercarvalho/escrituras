# Páginas do Leslau 1987 (ou do Lexicon de Dillmann, prefixo x) lado a lado, para abrir verbetes em imagem.
# Uso: python -I leslau.py SAIDA PDF[t|b|f] ...  (t = metade de cima, b = de baixo, f = página inteira); x123t = Lexicon
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz, numpy as np
R = r"C:/Claude/Projetos/Escrituras/"
D = {"l": fitz.open(R + "01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf"),
     "x": fitz.open(R + "03-dicionarios/Dillmann 1865 - Lexicon linguae aethiopicae.pdf")}
out = sys.argv[1]; partes = []
for s in sys.argv[2:]:
    arq = "x" if s[0] == "x" else "l"; s = s.lstrip("x")
    meia = s[-1] if s[-1] in "tbf" else "f"; pag = int(s.rstrip("tbf"))
    p = D[arq][pag - 1]; r = p.rect
    y0, y1 = {"t": (0.03, 0.53), "b": (0.48, 0.97), "f": (0.03, 0.97)}[meia]
    z = 1.6 if meia != "f" else 1.25
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(r.x0 + .04 * r.width, r.y0 + y0 * r.height, r.x1 - .03 * r.width, r.y0 + y1 * r.height), colorspace=fitz.csGRAY)
    partes.append(np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width))
h = max(q.shape[0] for q in partes)
img = np.hstack(sum([[np.pad(q, ((0, h - q.shape[0]), (0, 0)), constant_values=255), np.zeros((h, 4), np.uint8)] for q in partes], [])[:-1])
fitz.Pixmap(fitz.csGRAY, img.shape[1], img.shape[0], img.tobytes(), False).save(out); print(out, img.shape)

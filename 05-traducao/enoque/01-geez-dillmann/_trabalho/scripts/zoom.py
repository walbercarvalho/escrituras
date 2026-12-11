# Recortes ampliados de páginas de PDF, empilhados num PNG só (conferência de letras).
# Uso: python -I zoom.py SAIDA ARQ:PAG:x0:y0:x1:y1[:zoom] ...  (x, y em fração da página)
# ARQ: d = Dillmann 1851, c = Charles 1906, l = Leslau 1987, x = Lexicon de Dillmann 1865, k = Knibb
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz, numpy as np
R = r"C:/Claude/Projetos/Escrituras/"
PDF = {"d": R + "01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf",
       "c": R + "01-fontes/geez-enoque/Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf",
       "l": R + "01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf",
       "x": R + "03-dicionarios/Dillmann 1865 - Lexicon linguae aethiopicae.pdf",
       "k": R + "02-apoio-ingles/Books Of Enoch - Complete.pdf"}
docs = {}
out = sys.argv[1]; partes = []
for spec in sys.argv[2:]:
    c = spec.split(":"); arq, pag = c[0], int(c[1]); x0, y0, x1, y1 = map(float, c[2:6])
    z = float(c[6]) if len(c) > 6 else 6
    d = docs.setdefault(arq, fitz.open(PDF[arq])); p = d[pag - 1]; r = p.rect
    clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip, colorspace=fitz.csGRAY)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    partes.append(a); partes.append(np.zeros((6, a.shape[1]), np.uint8))
w = max(p.shape[1] for p in partes)
img = np.vstack([np.pad(p, ((0, 0), (0, w - p.shape[1])), constant_values=255 if p.any() else 0) for p in partes])
pm = fitz.Pixmap(fitz.csGRAY, img.shape[1], img.shape[0], img.tobytes(), False)
pm.save(out); print(out, img.shape)

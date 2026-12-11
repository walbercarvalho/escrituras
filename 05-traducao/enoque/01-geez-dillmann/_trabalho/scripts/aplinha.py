# Linhas de qualquer página de Dillmann 1851 (aparato incluído), medidas na hora, em metades ampliadas.
# Uso: python -I aplinha.py SAIDA PAG L1-L2 [zoom] [metades]   (linhas contadas de 1, de cima para baixo)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pagina, numpy as np, pymupdf as fitz
out, pag = sys.argv[1], int(sys.argv[2]); a, b = map(int, sys.argv[3].split("-"))
z = float(sys.argv[4]) if len(sys.argv) > 4 else 3.5; nm = int(sys.argv[5]) if len(sys.argv) > 5 else 2
im = pagina.imagem(pag); h, w = im.shape
cols = im[int(h * .06):int(h * .92)].sum(0); xs = np.where(cols > 3)[0]; x0, x1 = xs[0], xs[-1]
L = pagina.linhas(im, x0, x1)
print("linhas", len(L))
p = pagina.doc()[pag - 1]; partes = []
for i in range(a - 1, min(b, len(L))):
    y0, y1 = L[i][0] / 4 - 3, L[i][1] / 4 + 3
    for k in range(nm):
        xa = x0 / 4 + k * (x1 - x0) / 4 / nm - (8 if k else 0); xb = x0 / 4 + (k + 1) * (x1 - x0) / 4 / nm + 8
        pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(xa, y0, xb, y1), colorspace=fitz.csGRAY)
        partes += [np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width), np.zeros((4, 10), np.uint8)]
wm = max(q.shape[1] for q in partes)
img = np.vstack([np.pad(q, ((0, 0), (0, wm - q.shape[1])), constant_values=(0 if q.shape[0] == 4 else 255)) for q in partes])
fitz.Pixmap(fitz.csGRAY, img.shape[1], img.shape[0], img.tobytes(), False).save(out); print(out, img.shape)

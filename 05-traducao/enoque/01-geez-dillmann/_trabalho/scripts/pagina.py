# Análise de uma página de Dillmann 1851: linhas, números na margem e separadores (፡ e ።).
# Não lê letras: só mede manchas de tinta. Usado por mapear.py.
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import numpy as np
import pymupdf as fitz

PDF = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf"
ZOOM = 4.0
_doc = None

def doc():
    global _doc
    if _doc is None:
        _doc = fitz.open(PDF)
    return _doc

def imagem(pag):
    p = doc()[pag - 1]
    pix = p.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), colorspace=fitz.csGRAY)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    return a < 140  # tinta

def runs(v, minlen=1):
    """Trechos contíguos de True em v: lista de (ini, fim) com fim exclusivo."""
    v = np.concatenate([[False], v, [False]])
    d = np.diff(v.astype(np.int8))
    ini = np.where(d == 1)[0]
    fim = np.where(d == -1)[0]
    return [(a, b) for a, b in zip(ini, fim) if b - a >= minlen]

def linhas(b, x0=None, x1=None):
    """Linhas de texto: faixas de linhas de pixel com tinta; faixas altas demais
    (duas linhas encostadas) são cortadas no ponto de menos tinta."""
    h, w = b.shape
    x0 = int(w * 0.05) if x0 is None else x0
    x1 = int(w * 0.95) if x1 is None else x1
    prof = b[:, x0:x1].sum(1)
    rs = runs(prof > 2, 1)
    alt = sorted(c - a for a, c in rs if c - a > 25)
    med = alt[len(alt) // 2] if alt else 57
    out = []
    pend = list(rs)
    while pend:
        a, c = pend.pop(0)
        if c - a > 1.6 * med:
            meio = a + int(0.6 * med) + int(np.argmin(prof[a + int(0.6 * med):c - int(0.6 * med)]))
            pend[0:0] = [(a, meio), (meio + 1, c)]
            continue
        out.append((a, c))
    # faixas pequenas (pontos, sinais soltos) juntam-se à linha mais próxima
    grandes = [list(x) for x in out if x[1] - x[0] > 0.45 * med]
    for a, c in out:
        if c - a <= 0.45 * med and grandes:
            j = min(range(len(grandes)), key=lambda k: min(abs(grandes[k][0] - c), abs(grandes[k][1] - a)))
            if min(abs(grandes[j][0] - c), abs(grandes[j][1] - a)) > 15:
                continue
            grandes[j][0] = min(grandes[j][0], a)
            grandes[j][1] = max(grandes[j][1], c)
    return [(int(a), int(c)) for a, c in grandes]


def coluna(b):
    """Limites da coluna de texto (x0, x1) e da margem dos números (xm0, xm1)."""
    h, w = b.shape
    cols = b[int(h * 0.06):int(h * 0.9)].sum(0)
    rs = [r for r in runs(cols > 3, 2)]
    largo = max(rs, key=lambda r: r[1] - r[0])
    return largo, [r for r in rs if r[1] <= largo[0]]


def analisar(pag):
    """Devolve dict com as linhas da página; cada linha traz y, recuo, tinta na margem
    e a lista de separadores [(x, tipo)], tipo 'c' (፡) ou 'cc' (። impresso como ::)
    ou 'p' (outro sinal estreito, a conferir)."""
    b = imagem(pag)
    h, w = b.shape
    (x0, x1), margens = coluna(b)
    L = linhas(b, x0, x1)
    # a coluna bruta pode engolir os números da margem; a coluna real vai da mediana
    # dos inícios à mediana dos fins de linha (as linhas são justificadas)
    ini, fim = [], []
    for a, c in L:
        sg = runs(b[a:c, x0:x1].sum(0) > 0, 1)
        if sg:
            ini.append(sg[0][0] + x0)
            fim.append(sg[-1][1] + x0)
    if len(ini) > 5:
        x0 = int(np.median(ini))
        x1 = int(np.median(fim))
    out = []
    for a, c in L:
        s = b[a:c, x0 - 8:x1 + 8]
        segs = runs(s.sum(0) > 0, 1)
        seps = []
        for sx0, sx1 in segs:
            wd = sx1 - sx0
            if wd > 22:
                continue
            sub = s[:, sx0:sx1]
            rr = runs(sub.sum(1) > 0, 1)
            if len(rr) == 2 and all(r1 - r0 < 22 for r0, r1 in rr) and rr[1][0] - rr[0][1] > 6:
                seps.append([int(sx0 + x0 - 8), 'c'])
            elif len(rr) in (3, 4) and all(r1 - r0 < 16 for r0, r1 in rr) and int(sub.sum()) < 520:
                seps.append([int(sx0 + x0 - 8), 's'])  # ፤ impresso: traço, ponto, ponto, traço
            else:
                seps.append([int(sx0 + x0 - 8), 'p:%d:%d' % (wd, len(rr))])
        # junta ':' ':' encostados em '::'
        j = []
        for x, t in seps:
            if j and t == 'c' and j[-1][1] == 'c' and x - j[-1][0] < 40:
                j[-1][1] = 'cc'
            else:
                j.append([x, t])
        primeiro = segs[0][0] + x0 - 8 if segs else None
        ultimo = segs[-1][1] + x0 - 8 if segs else None
        marg = int(b[a:c, max(0, x0 - 120):x0 - 12].sum())
        margd = int(b[a:c, x1 + 12:min(w, x1 + 120)].sum())
        out.append({"y": [int(a), int(c)], "x_ini": int(primeiro) if primeiro is not None else None,
                    "x_fim": int(ultimo) if ultimo is not None else None,
                    "margem": marg, "margem_d": margd, "seps": j, "nsegs": len(segs)})
    return {"pag": pag, "col": [int(x0), int(x1)], "linhas": out}

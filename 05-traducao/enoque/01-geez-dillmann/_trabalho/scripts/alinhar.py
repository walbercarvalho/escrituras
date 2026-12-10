# Alinha as palavras impressas de cada capítulo (larguras medidas entre os sinais na imagem)
# com as palavras de HaCohen (número de letras), por programação dinâmica.
# Permite: 1 impressa = 1 HaCohen; 1 impressa = 2 HaCohen (sinal não detectado);
# 2 impressas = 1 HaCohen (sinal falso). Devolve, para cada sinal impresso, o índice da
# palavra de HaCohen que ele fecha.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen

PX_LETRA = 63.6   # largura média de uma letra na imagem a 4x (mediana medida nos capítulos 1, 2, 12 e 14)
SEP_W = 40.0      # espaço + sinal + espaço

def palavras_impressas(linhas):
    """linhas: lista de dicts com 'seps' (já sem os sinais do cabeçalho), 'x_ini', 'col', 'ini_x'.
    Devolve lista de palavras: {largura, tipo do sinal que a fecha, linha, i_sinal}."""
    out = []
    acc = 0.0
    for li, l in enumerate(linhas):
        x = l.get("ini_x", l["col"][0])
        for si, (sx, t) in enumerate(l["seps"]):
            acc += max(0.0, sx - x)
            out.append({"w": acc, "t": t, "li": li, "si": si})
            acc = 0.0
            x = sx + (30 if t == "cc" else 14)
        fim = min(l["x_fim"], l["col"][1] + 4) if l["x_fim"] is not None else x
        acc += max(0.0, fim - x)
    if acc > 20:
        out.append({"w": acc, "t": "", "li": len(linhas) - 1, "si": None})
    return out

TIPO = {"፡": "c", "።": "cc", "፤": "s", "": ""}

def custo_par(w, letras, tipo_imp, tipo_hc):
    esperado = letras * PX_LETRA
    c = abs(w - esperado) / (PX_LETRA * 1.2)
    if tipo_imp != tipo_hc:
        c += 0.8 if {tipo_imp, tipo_hc} <= {"c", "cc"} else 1.5
    return c

def alinhar(imp, hc):
    """imp: palavras impressas; hc: [(letras, tipo)]. Devolve lista de pares (i_imp_fim, j_hc_fim)."""
    n, m = len(imp), len(hc)
    INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            d = D[i][j]
            if d >= INF:
                continue
            # 1:1
            if i < n and j < m:
                c = d + custo_par(imp[i]["w"], hc[j][0], imp[i]["t"], hc[j][1])
                if c < D[i + 1][j + 1]:
                    D[i + 1][j + 1] = c; B[i + 1][j + 1] = (i, j, "1:1")
            # 1 impressa = 2 HaCohen (sinal impresso não detectado)
            if i < n and j + 1 < m:
                c = d + 2.5 + custo_par(imp[i]["w"], hc[j][0] + hc[j + 1][0] + SEP_W / PX_LETRA, imp[i]["t"], hc[j + 1][1])
                if c < D[i + 1][j + 2]:
                    D[i + 1][j + 2] = c; B[i + 1][j + 2] = (i, j, "1:2")
            # 2 impressas = 1 HaCohen (sinal falso)
            if i + 1 < n and j < m:
                c = d + 2.5 + custo_par(imp[i]["w"] + imp[i + 1]["w"], hc[j][0], imp[i + 1]["t"], hc[j][1])
                if c < D[i + 2][j + 1]:
                    D[i + 2][j + 1] = c; B[i + 2][j + 1] = (i, j, "2:1")
            # palavra sobrando de um lado (último recurso)
            if i < n and D[i + 1][j] > d + 6:
                D[i + 1][j] = d + 6; B[i + 1][j] = (i, j, "1:0")
            if j < m and D[i][j + 1] > d + 6:
                D[i][j + 1] = d + 6; B[i][j + 1] = (i, j, "0:1")
    caminho = []
    i, j = n, m
    while (i, j) != (0, 0):
        pi, pj, op = B[i][j]
        caminho.append((pi, pj, i, j, op))
        i, j = pi, pj
    caminho.reverse()
    return D[n][m], caminho

def hc_palavras(cap):
    t, tk = hacohen.tokens(cap)
    return t, tk, [(b - a, TIPO.get(s, "c")) for a, b, s in tk]

# Junta as páginas analisadas (paginas.json) em capítulos e versículos de Dillmann 1851.
# Capítulo: linha recuada que começa com "ክፍል : N ::". Versículo: linha com número na margem
# externa (esquerda nas páginas PDF pares, direita nas ímpares); o versículo começa depois
# do primeiro "::" dessa linha ou, se a linha anterior terminou em "::", no começo da linha.
# Cada separador impresso (፡, ።, ፤) fecha uma palavra; a contagem liga a imagem ao texto de HaCohen.
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen

P = json.load(open(os.path.join(AQUI, "..", "paginas.json"), encoding="utf-8"))
LIMIAR_MARGEM = int(os.environ.get("LIMIAR_MARGEM", "250"))

# Ordem das páginas impressas no PDF (lida nos cabeçalhos em 10/12/2026, mosaicos numeros-0 a 2):
# PDF 7-55 = p. 1-49; PDF 56-67 repetem p. 40-49 (46 e 47 duas vezes); PDF 68-87 = p. 50-69;
# PDF 88-89 repetem p. 68-69; PDF 90-99 = p. 70-79; PDF 100-101 repetem p. 78-79; PDF 102-113 = p. 80-91.
# O PDF 55 (p. 49) tem uma mão sobre a metade de baixo; usa-se o reescaneamento PDF 67.
ORDEM = list(range(7, 55)) + [67] + list(range(68, 88)) + list(range(90, 100)) + list(range(102, 114))
REPETIDAS = {55: 67, 56: 46, 57: 47, 58: 48, 59: 49, 60: 50, 61: 51, 62: 52, 63: 53, 64: 52, 65: 53,
             66: 54, 88: 86, 89: 87, 100: 98, 101: 99}  # PDF não usado: PDF usado

def impressa(pdf):
    i = ORDEM.index(pdf)
    return i + 1

PG = {pg["pag"]: pg for pg in P}

def linhas_corridas():
    for n in ORDEM:
        pg = PG[n]
        x0, x1 = pg["col"]
        for i, l in enumerate(pg["linhas"]):
            if i == 0 and pg["pag"] != 7:
                continue  # cabeçalho corrido e número da página
            if l["x_ini"] is None:
                continue
            centrada = l["x_ini"] - x0 > 150 and x1 - l["x_fim"] > 150
            if centrada and pg["pag"] == 7:
                continue  # títulos da primeira página
            if not l["seps"] and l["x_fim"] - l["x_ini"] < 0.3 * (x1 - x0):
                continue  # assinatura de caderno ou reclamo no pé da página
            m = l["margem"] if pg["pag"] % 2 == 0 else l["margem_d"]
            seps = [s for s in l["seps"] if s[1] in ("c", "cc", "s")]
            yield {"pag": pg["pag"], "lin": i, "y": l["y"], "recuo": l["x_ini"] - x0,
                   "x_fim": l["x_fim"], "col": [x0, x1], "marg": m, "seps": seps,
                   "centrada": centrada}

def _cab_info(l):
    """Padrão do cabeçalho "ክፍል : N ::" medido pelos sinais a partir da margem da coluna
    (o recuo do cabeçalho é ~110 px e "ክፍል" ~178 px na imagem a 4x)."""
    off = [x - l["col"][0] for x, t in l["seps"]]
    tp = [t for x, t in l["seps"]]
    padrao = False
    if len(off) > 1 and tp[0] == "c" and 215 <= off[0] <= 350 and (
            50 <= off[1] - off[0] <= 210 or
            any(tp[j] == "cc" and 50 <= off[j] - off[0] <= 230 for j in range(1, len(tp)))):
        padrao = True
    elif off and tp[0] == "cc" and 330 <= off[0] <= 500:
        padrao = True
    k = None
    if padrao:
        k = next((j for j, t in enumerate(tp) if t == "cc" and off[j] - off[0] < 230), None)
        if k is None:
            k = 1 if tp[0] == "c" else 0
    return padrao, k


# Cabeçalhos que o padrão não reconheceu, conferidos na imagem: capítulo -> (PDF, linha)
FORCAR = {79: (73, 20), 90: (90, 19), 94: (97, 21), 105: (109, 25)}


def capitulos():
    """Divide as linhas em capítulos. Candidato a cabeçalho: linha com o padrão "ክፍል : N ::"
    depois de uma linha curta ou com recuo. Entre os candidatos, escolhe o mais próximo do ponto
    previsto pela contagem de palavras de HaCohen (a contagem só guia; o corte é na imagem)."""
    L = [l for l in linhas_corridas()]
    cand = []
    curta = True
    for i, l in enumerate(L):
        if l["centrada"]:
            continue
        padrao, k = _cab_info(l)
        if padrao:
            cand.append(i)
        curta = bool(l["seps"]) and l["col"][1] - l["seps"][-1][0] > 150
    # palavras acumuladas antes de cada linha (sem descontar cabeçalhos)
    acum = [0]
    for l in L:
        acum.append(acum[-1] + (0 if l["centrada"] else len(l["seps"])))
    inicio = [cand[0]]
    for n in range(1, 108):
        _, tk = hacohen.tokens(n)
        alvo = acum[inicio[-1]] + 2 + len(tk)  # 2 sinais do cabeçalho
        if n + 1 in FORCAR:
            inicio.append(next(i for i, l in enumerate(L) if (l["pag"], l["lin"]) == FORCAR[n + 1]))
            continue
        seguintes = [c for c in cand if c > inicio[-1]]
        if not seguintes:
            break
        melhor = min(seguintes, key=lambda c: abs(acum[c] - alvo))
        inicio.append(melhor)
    caps = []
    for n, a in enumerate(inicio):
        b = inicio[n + 1] if n + 1 < len(inicio) else len(L)
        ls = []
        for i in range(a, b):
            l = dict(L[i])
            if i == a:
                l["cab"] = _cab_info(l)[1]
                if l["cab"] is None:  # cabeçalho forçado: sinais até o primeiro "::"
                    l["cab"] = next(j for j, s in enumerate(l["seps"]) if s[1] == "cc")
            if l["centrada"]:
                l["ignorar"] = True
            ls.append(l)
        caps.append({"linhas": ls})
    return caps


def montar():
    import alinhar
    caps = capitulos()
    res = []
    for n, c in enumerate(caps, 1):
        ls = [dict(l) for l in c["linhas"] if not l.get("ignorar")]
        k = ls[0]["cab"]
        ls[0]["ini_x"] = ls[0]["seps"][k][0] + 30
        ls[0]["seps"] = ls[0]["seps"][k + 1:]
        imp = alinhar.palavras_impressas(ls)
        t, tk, hc = alinhar.hc_palavras(n)
        custo, cam = alinhar.alinhar(imp, hc)
        # sinal impresso (linha, índice) -> fronteira de palavra em HaCohen (índice da próxima palavra)
        fronteira = {}
        ops = {}
        for pi, pj, i, j, op in cam:
            ops[op] = ops.get(op, 0) + 1
            if op in ("1:1", "1:2", "2:1"):
                w = imp[i - 1]
                if w["si"] is not None:
                    fronteira[(w["li"], w["si"])] = j
        versos = [{"v": 1, "palavra": 0, "pag": ls[0]["pag"], "lin": ls[0]["lin"], "como": "cabeçalho",
                   "y": ls[0]["y"], "x_corte": ls[0]["ini_x"] - 30}]
        avisos = []
        for li, l in enumerate(ls):
            if li == 0 or l["marg"] <= LIMIAR_MARGEM:
                continue
            ant = ls[li - 1]
            ant_cc = bool(ant["seps"]) and ant["seps"][-1][1] == "cc" and ant["col"][1] - ant["seps"][-1][0] < 90
            ccs = [si for si, sp in enumerate(l["seps"]) if sp[1] == "cc"]
            como = []
            x_corte = None
            if ant_cc:
                chave = (li - 1, len(ant["seps"]) - 1)
                como.append("início da linha")
                x_corte = l["col"][0] - 10
                if ccs and ccs[0] < len(l["seps"]) - 1:
                    como.append("há :: no meio da linha")
            elif ccs:
                chave = (li, ccs[0])
                como.append("depois do ::")
                x_corte = l["seps"][ccs[0]][0] + 30
                if len(ccs) > 1:
                    como.append("há mais de um :: na linha")
            else:
                chave = None
                como.append("linha sem ::")
            pal = fronteira.get(chave) if chave else None
            if pal is None:
                avisos.append("v%d sem ponto de corte" % (len(versos) + 1))
            versos.append({"v": len(versos) + 1, "palavra": pal, "pag": l["pag"], "lin": l["lin"],
                           "como": "; ".join(como), "marg": l["marg"], "y": l["y"], "x_corte": x_corte})
        res.append({"cap": n, "pdf_ini": ls[0]["pag"], "imp_palavras": len(imp), "hc_palavras": len(hc),
                    "custo": round(custo, 1), "ops": ops, "versos": versos, "avisos": avisos})
    return res

def corrigir(res):
    """Aplica correcoes.json: pontos de corte lidos na imagem onde o alinhamento errou.
    "inicio": palavras com que o versículo começa; "antes": palavras que fecham o anterior.
    A busca começa depois do início do versículo anterior; cada palavra casa pelo começo."""
    import hacohen
    cor = json.load(open(os.path.join(AQUI, "..", "correcoes.json"), encoding="utf-8"))
    por_cap = {r["cap"]: r for r in res}
    for c in cor:
        r = por_cap[c["cap"]]
        t, tk = hacohen.tokens(c["cap"])
        pal = [t[a:b] for a, b, s in tk]
        v = r["versos"][c["v"] - 1]
        ini = r["versos"][c["v"] - 2]["palavra"] + 1
        seq = c.get("inicio") or c["antes"]
        achou = next((i for i in range(ini, len(pal) - len(seq) + 1)
                      if all(pal[i + k].startswith(w) for k, w in enumerate(seq))), None)
        if achou is None:
            r["avisos"].append("correção de v%d não achou %s" % (c["v"], " ".join(seq)))
            continue
        v["palavra"] = achou if "inicio" in c else achou + len(seq)
        v["como"] = "corrigido à mão: " + c["motivo"]
        v["x_corte"] = None
        r["avisos"] = [a for a in r["avisos"] if a != "v%d sem ponto de corte" % c["v"]]
    return res

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    res = corrigir(montar())
    for r in res:
        print(r["cap"], r["pdf_ini"], len(r["versos"]), r["imp_palavras"], r["hc_palavras"], r["custo"], r["ops"], r["avisos"])
    json.dump(res, open(os.path.join(AQUI, "..", "mapa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

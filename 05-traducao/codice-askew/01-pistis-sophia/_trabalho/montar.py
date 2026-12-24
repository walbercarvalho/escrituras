"""Monta um capítulo da Pistis Sophia a partir do rascunho de trabalho.

Uso: python -I montar.py CAP [CAP ...]

Lê   _trabalho/fonte/cap-NNN.txt            (copta da fonte digital, uma frase por linha; extrair.py)
     _trabalho/pistis-sophia-NNN-rascunho.txt (português, análise, trocas F37, diferenças, notas, termos)
     _trabalho/pistis-sophia-NNN-cabecalho.json (trecho, conferência, data, estado)
Grava _trabalho/pistis-sophia-NNN-dados.json  (o que o leitor fluido lê)
      pistis-sophia-NNN.md                    (versão de estudo)
      _trabalho/pistis-sophia-NNN-analise.md  (análise anterior à tradução)
E confere: frases sem português ou sem análise, trocas que não acharam a palavra, travessão longo,
e a contagem de ⲁⲩⲱ, ⲟⲩⲇⲉ e ⲁⲗⲗⲁ contra e, nem e mas (só aponta; o julgamento é frase a frase).
"""
import sys, os, re, json, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(AQUI)
TRACOS = "\u0304\u0305\ufe24\ufe25\ufe26"


def traco(s):
    """Põe todos os traços por cima no sinal que a fonte digital usa (U+0305)."""
    return re.sub("[" + TRACOS + "]", "\u0305", s)


def esqueleto(s):
    return "".join(c for c in s if not unicodedata.combining(c))


def le_fonte(cap):
    frases = []
    for linha in open(os.path.join(AQUI, "fonte", f"cap-{cap:03d}.txt"), encoding="utf-8"):
        linha = linha.rstrip("\n")
        if not linha.strip():
            continue
        ref, _aq, texto = linha.split("\t", 2)
        texto = re.sub(r"\s*\{AQ\d+\}\s*", " ", texto).replace("|||", "[...]").strip()  # ||| é a lacuna da fonte digital (10:3)
        c, f = ref.split(".")
        frases.append([f"{c}:{f}", texto])
    return frases


def le_rascunho(cap):
    r = {"pt": {}, "an": {}, "trocas": [], "difs": [], "notas": [], "termos": []}
    ref = campo = None
    for linha in open(os.path.join(AQUI, f"pistis-sophia-{cap:03d}-rascunho.txt"), encoding="utf-8"):
        linha = linha.rstrip("\n")
        if linha.startswith("# ") or not linha.strip():
            continue
        if linha.startswith("=== "):
            ref, campo = linha[4:].strip(), None
        elif linha.startswith("PT: "):
            campo = "pt"; r["pt"][ref] = linha[4:].strip()
        elif linha.startswith("AN: "):
            campo = "an"; r["an"][ref] = linha[4:].strip()
        elif linha.startswith("%%% "):
            p = [x.strip() for x in linha[4:].split("|")]
            r["trocas"].append({"ref": p[0], "esqueleto": p[1], "trabalho": traco(p[2]), "onde": p[3], "motivo": p[4]})
        elif linha.startswith("+++ "):
            r["difs"].append(linha[4:].strip())
        elif linha.startswith("### "):
            p = [x.strip() for x in linha[4:].split("|", 2)]
            r["notas"].append({"id": p[0], "frases": p[1], "texto": p[2]})
        elif linha.startswith("*** "):
            r["termos"].append(linha[4:].strip())
        elif campo:
            r[campo][ref] += " " + linha.strip()
    return r


def monta(cap):
    frases = le_fonte(cap)
    r = le_rascunho(cap)
    cab = json.load(open(os.path.join(AQUI, f"pistis-sophia-{cap:03d}-cabecalho.json"), encoding="utf-8"))
    avisos = []
    por_ref = dict((a, b) for a, b in frases)
    for t in r["trocas"]:
        palavras = por_ref[t["ref"]].split(" ")
        alvo = t["esqueleto"].split(" ")  # a troca pode pegar mais de uma palavra seguida
        n = len(alvo)
        achos = [i for i in range(len(palavras) - n + 1) if [esqueleto(p) for p in palavras[i:i + n]] == alvo]
        if len(achos) != 1:
            avisos.append(f"troca {t['ref']} {t['esqueleto']!r}: {len(achos)} ocorrências")
            t["recebida"] = "?"
            continue
        i = achos[0]
        t["recebida"] = " ".join(palavras[i:i + n])
        palavras[i:i + n] = [t["trabalho"]]
        por_ref[t["ref"]] = " ".join(palavras)
    registros = []
    for ref, _ in frases:
        if ref not in r["pt"] or ref not in r["an"]:
            avisos.append(f"{ref}: falta português ou análise")
        registros.append({"unidade": ref, "original": por_ref[ref], "analise": r["an"].get(ref, ""), "portugues": r["pt"].get(ref, "")})
    for ref in r["pt"]:
        if ref not in por_ref:
            avisos.append(f"{ref}: está no rascunho e não na fonte")
    d = dict(cab)
    d.update({"capitulo": cap, "registros": registros, "trocas": r["trocas"], "diferencas": r["difs"], "notas": r["notas"], "termos_novos": r["termos"]})
    # conferências mecânicas
    tudo = json.dumps(d, ensure_ascii=False)
    if "\u2014" in tudo:
        avisos.append("há travessão longo")
    conta = {"ⲁⲩⲱ": 0, "ⲟⲩⲇⲉ": 0, "ⲁⲗⲗⲁ": 0, "e": 0, "nem": 0, "mas": 0}
    for g in registros:
        o = esqueleto(g["original"])
        pt = re.sub(r"\([^)]*\)", "", g["portugues"]).lower()
        n = {"ⲁⲩⲱ": len(re.findall(r"(?<![\u2c80-\u2cff\u03e2-\u03ef])ⲁⲩⲱ(?![\u2c80-\u2cff\u03e2-\u03ef])", o)),
             "ⲟⲩⲇⲉ": len(re.findall(r"(?<![\u2c80-\u2cff\u03e2-\u03ef])ⲟⲩⲇⲉ(?![\u2c80-\u2cff\u03e2-\u03ef])", o)),
             "ⲁⲗⲗⲁ": len(re.findall(r"(?<![\u2c80-\u2cff\u03e2-\u03ef])ⲁⲗⲗⲁ(?![\u2c80-\u2cff\u03e2-\u03ef])", o)),
             "e": len(re.findall(r"\be\b", pt)), "nem": len(re.findall(r"\bnem\b", pt)), "mas": len(re.findall(r"\bmas\b", pt))}
        for k in conta:
            conta[k] += n[k]
        mn = len(re.findall(r"(?<![\u2c80-\u2cff\u03e2-\u03ef])ⲙⲛ(?=[\u2c80-\u2cff\u03e2-\u03ef])", o))
        if n["ⲁⲩⲱ"] > n["e"] or n["ⲟⲩⲇⲉ"] != n["nem"] or n["ⲁⲗⲗⲁ"] != n["mas"]:
            avisos.append(f"{g['unidade']}: ⲁⲩⲱ {n['ⲁⲩⲱ']} / e {n['e']} (ⲙⲛ̅ {mn}); ⲟⲩⲇⲉ {n['ⲟⲩⲇⲉ']} / nem {n['nem']}; ⲁⲗⲗⲁ {n['ⲁⲗⲗⲁ']} / mas {n['mas']}")
    d["contagem"] = conta
    json.dump(d, open(os.path.join(AQUI, f"pistis-sophia-{cap:03d}-dados.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    open(os.path.join(PASTA, f"pistis-sophia-{cap:03d}.md"), "w", encoding="utf-8", newline="\n").write(estudo(d))
    open(os.path.join(AQUI, f"pistis-sophia-{cap:03d}-analise.md"), "w", encoding="utf-8", newline="\n").write(analise(d))
    open(os.path.join(AQUI, f"pistis-sophia-{cap:03d}-avisos.txt"), "w", encoding="utf-8", newline="\n").write(
        "\n".join(avisos + ["contagem: " + json.dumps(conta, ensure_ascii=False)]) + "\n")
    print(cap, len(registros), "frases;", len(r["trocas"]), "trocas;", len(r["notas"]), "notas;", len(avisos), "avisos")


def estudo(d):
    c = d["capitulo"]
    s = [f"# Pistis Sophia (Códice Askew), capítulo {c}", "",
         f"- Livro: {d['livro']}",
         f"- Trecho: {d['trecho']}",
         f"- Texto-base: {d['fonte']}",
         f"- Conferência: {d['conferencia']}",
         f"- Data: {d['data']}.",
         f"- Estado: {d['estado']}",
         "- Convenções: copta acima do português; a referência é capítulo:frase da fonte digital; [palavras] acrescentadas para a frase fechar em português ou supridas pelo editor; [?] dúvida aberta (F28); termo preservado com a escrita original e o sentido entre parênteses na primeira vez do capítulo (F11).",
         "- Análise frase a frase e páginas dos dicionários: [_trabalho](_trabalho/).", "", "## Texto", ""]
    for g in d["registros"]:
        s += [f"**{g['unidade']}**", "", g["original"], "", g["portugues"], ""]
    s += ["## Trocas registradas na linha copta (F37)", "",
          "Os arquivos de 01-fontes não mudam. Cada troca foi feita depois de ampliar a página do impresso, olhar o aparato e conferir a forma; onde ficou dúvida, vale a forma recebida.", "",
          "| Frase | Forma recebida (fonte digital) | Forma de trabalho | Onde está no impresso | Motivo |", "|---|---|---|---|---|"]
    s += [f"| {t['ref']} | {t['recebida']} | {t['trabalho']} | {t['onde']} | {t['motivo']} |" for t in d["trocas"]]
    if not d["trocas"]:
        s = s[:-2] + ["Nenhuma troca neste capítulo."]
    s += ["", "## Diferenças entre a fonte digital e Schmidt que não viraram troca", ""]
    s += [f"- {x}" for x in d["diferencas"]]
    s += ["", "## Notas", ""]
    for n in d["notas"]:
        s += [f"<a id=\"{n['id'].lower()}\"></a>**{n['id']}** ({n['frases']}). {n['texto']}", ""]
    s += ["## Termos novos enviados ao glossário", ""] + [f"- {t}" for t in d["termos_novos"]] + [""]
    return "\n".join(s)


def analise(d):
    c = d["capitulo"]
    s = [f"# Pistis Sophia, capítulo {c}: análise anterior à tradução", "",
         "Forma, função e página do dicionário consultado. Azevedo e Abbott-Smith: abertos em imagem (página impressa = PDF − 46 e PDF − 14). Strong (grego do Novo Testamento, edição AGES 1997): lido pela camada de texto do PDF, com o número do verbete e a página do PDF (strong_achar.py). Onde a consulta é de outra sessão, a análise diz.", ""]
    for g in d["registros"]:
        s += [f"## {g['unidade']}", "", g["original"], "", g["analise"], "", f"Português: {g['portugues']}", ""]
    return "\n".join(s)


for a in sys.argv[1:]:
    monta(int(a))

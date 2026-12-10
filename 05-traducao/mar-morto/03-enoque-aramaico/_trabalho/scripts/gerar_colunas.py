# Gera os arquivos das colunas ii-vi de 4Q201 a partir de dados_ii_vi.py.
# Saída: 4q201-coluna-X.md (tradução) e, em _trabalho/, -analise.md, -consultas.md,
# -conferencia.md e -dados.json. O aramaico de cada linha vem do arquivo de fonte,
# nunca digitado à mão. As referências {J:chave} são preenchidas por jastrow.json.
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRAB = AQUI.parent
PASTA = TRAB.parent
sys.path.insert(0, str(AQUI))
import dados_ii_vi as D  # noqa: E402

FONTE = TRAB / "4q201-colunas-i-vi-original.txt"
JAS = json.loads((AQUI / "jastrow.json").read_text(encoding="utf-8"))


def ler_fonte():
    cols, atual = {}, None
    for linha in FONTE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"## Coluna (\w+)", linha)
        if m:
            atual = m.group(1)
            cols[atual] = {}
            continue
        if atual and "\t" in linha:
            num, txt = linha.split("\t", 1)
            cols[atual][num] = txt
    return cols


def mostrar(txt):
    # ⟦acima da linha impressa: X⟧ vira ‹X›
    return re.sub(r"\s?⟦acima da linha impressa: ([^⟧]+)⟧", r"‹\1›", txt)


def ref(chave):
    e = JAS[chave]
    return f"Jastrow {e['pag']}"


def preencher(txt):
    def troca(m):
        return ref(m.group(1))
    out = re.sub(r"\{J:([^}]+)\}", troca, txt)
    assert "{J:" not in out, out
    return out


def gerar(col):
    dados = D.COLUNAS[col]
    fonte = ler_fonte()[col]
    linhas = []
    for L in dados["linhas"]:
        assert L["numero"] in fonte, (col, L["numero"])
        linhas.append({
            "numero": L["numero"],
            "versos": L["versos"],
            "original": mostrar(fonte[L["numero"]]),
            "conservado_milik": L["milik"],
            "analise": preencher(L["analise"]),
            "portugues": L["pt"],
            "conferencia": preencher(L["conf"]),
        })
    assert [L["numero"] for L in linhas] == list(fonte.keys()), (col, "linhas da fonte")
    notas = [{"id": n[0], "linhas": n[1], "texto": preencher(n[2])} for n in dados["notas"]]
    base = f"4q201-coluna-{col}"

    js = {
        "material": "1 Enoque aramaico",
        "testemunho": "4Q201 (4QEna ar)",
        "coluna": col,
        "versos": dados["versos"],
        "paginas_pdf": dados["pdf"],
        "paginas_impressas": dados["impressas"],
        "fonte": "01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf",
        "conferencia": dados["milik"],
        "linhas": linhas,
        "notas": notas,
        "termos_glossario": dados["termos"],
        "estado": D.ESTADO,
        "data": D.DATA,
    }
    (TRAB / f"{base}-dados.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")

    # tradução
    t = [f"# 1 Enoque aramaico, 4Q201 (4QEna ar), coluna {col}", ""]
    t += [
        "- Livro: Chanokh (Enoque); título tradicional 1 Enoque.",
        f"- Trecho: 1 Enoque {dados['versos']}.",
        f"- Texto-base: transcrição aramaica em García Martínez e Tigchelaar, The Dead Sea Scrolls Study Edition, 1999, {dados['impressas_txt']} (F84).",
        f"- Conferência do conservado: J. T. Milik, The Books of Enoch, 1976, {dados['milik']}.",
        "- Fonte: 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf.",
        f"- Data: {D.DATA}.",
        f"- Estado: {D.ESTADO}.",
        f"- Unidade: {dados['unidade']}",
        D.CONVENCOES,
        "- Análise anterior à tradução, consultas e conferência: [_trabalho](_trabalho/).",
        "",
        "## Texto",
        "",
    ]
    for L in linhas:
        t += [f"**{col},{L['numero']}**", "", L["original"], "", L["portugues"], ""]
    t += ["## Notas da coluna", ""]
    for n in notas:
        t += [f"### {n['id']}: {n['linhas']}", "", n["texto"], ""]
    t += ["## Termos enviados ao glossário", ""]
    t += [f"- {x}" for x in dados["termos"]]
    (PASTA / f"{base}.md").write_text("\n".join(t) + "\n", encoding="utf-8")

    # análise
    a = [f"# Análise anterior ao português: 4Q201 {col}", "",
         f"Data: {D.DATA}. Fonte: Study Edition {dados['impressas_txt']}. Conservado conferido na transcrição diplomática de Milik, {dados['milik_diplomatica']}. A análise foi escrita antes da comparação com o inglês da Study Edition.", ""]
    for L in linhas:
        a += [f"## Linha {L['numero']} (1 Enoque {L['versos']})", "",
              f"Study Edition: {L['original']}", "",
              f"Milik, só o conservado: {L['conservado_milik']}", "",
              L["analise"], ""]
    (TRAB / f"{base}-analise.md").write_text("\n".join(a) + "\n", encoding="utf-8")

    # conferência
    c = [f"# Conferência: 4Q201 {col}", "",
         f"Data: {D.DATA}. Releitura do português contra a Study Edition, palavra por palavra, conferindo cada e, preposições, pronomes, forma dos verbos e colchetes (AGENTS.md, método, passo 5).", ""]
    for L in linhas:
        c += [f"## {col},{L['numero']}", "", L["original"], "", L["portugues"], "", L["conferencia"], ""]
    c += [preencher(dados["conf_final"]), ""]
    (TRAB / f"{base}-conferencia.md").write_text("\n".join(c) + "\n", encoding="utf-8")

    # consultas
    k = [f"# Consultas: 4Q201 {col}", "",
         f"{D.DATA}. Jastrow, 1903. Imagens abertas nos verbetes, salvo onde se diz consulta anterior. Os verbetes vêm de corpora aramaicos posteriores; não provam sozinhos o sentido em Qumran.", "",
         "| Verbete | Sentido no verbete | Página | Linha |", "|---|---|---|---|"]
    for chave, linhas_uso in dados["consultas"]:
        e = JAS[chave]
        k.append(f"| {e['lema']} | {e['sentido']} | {e['pag']} | {linhas_uso} |")
    k += ["", preencher(dados["consultas_fim"]), ""]
    (TRAB / f"{base}-consultas.md").write_text("\n".join(k) + "\n", encoding="utf-8")
    print("gerada", col, len(linhas), "linhas", len(notas), "notas")


if __name__ == "__main__":
    for col in (sys.argv[1:] or list(D.COLUNAS)):
        gerar(col)

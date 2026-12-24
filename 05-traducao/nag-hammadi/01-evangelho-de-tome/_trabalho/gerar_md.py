"""Gera, a partir de _trabalho/tome-NN-dados.json, a versão de estudo tome-NN.md
e a análise _trabalho/tome-NN-analise.md. Uso: python gerar_md.py 32 [33 ...]"""
import sys, os, json

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(AQUI)


def estudo(d):
    p = d["pagina"]
    s = [f"# Evangelho de Tomé (NHC II,2), página {p}", "",
         "- Livro: Evangelho de Tomé; o título do códice, peuaggelion pkata thōmas (ⲡⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲡⲕⲁⲧⲁ ⲑⲱⲙⲁⲥ, o evangelho segundo Thomas), está em 51,27-28.",
         f"- Trecho: linhas {d['linhas_codice']}; ditos: {d['ditos']}.",
         f"- Texto-base: {d['fonte']}",
         f"- Conferência: {d['conferencia']}",
         f"- Data: {d['data']}.",
         f"- Estado: {d['estado']}; dúvidas [?] pendentes (F28).",
         "- Convenções: copta acima do português; o número do dito entre parênteses onde ele começa (F113); [palavras] acrescentadas para a frase fechar em português; [?] dúvida.",
         "- Análise linha a linha e páginas dos dicionários: [_trabalho](_trabalho/).", "", "## Texto", ""]
    for l in d["linhas"]:
        s += [f"**{p},{l['numero']}**", "", l["original"], "", l["portugues"], ""]
    s += ["## Diferenças de sinal e de quebra de linha entre Dilley e Layton", ""]
    s += [f"- {x}" for x in d["diferencas_layton"]]
    s += ["", d.get("fecho_diferencas", "Nenhuma muda o sentido. Fica o texto de Dilley."), "", "## Notas", ""]
    for n in d["notas"]:
        s += [f"<a id=\"{n['id'].lower()}\"></a>**{n['id']}** ({n['linhas']}). {n['texto']}", ""]
    s += ["## Termos novos enviados ao glossário", ""] + [f"- {t}" for t in d["termos_novos"]] + [""]
    return "\n".join(s)


def analise(d):
    p = d["pagina"]
    s = [f"# Evangelho de Tomé, página {p}: análise anterior à tradução", "",
         "Forma, lema (o de Dilley quando não se diz outro), função e página do dicionário consultado em imagem.",
         "Azevedo: página impressa = PDF − 46. Abbott-Smith: página impressa = PDF − 14.", ""]
    for l in d["linhas"]:
        s += [f"## {p},{l['numero']}", "", l["original"], "", l["analise"], "", f"Português: {l['portugues']}", ""]
    return "\n".join(s)


for p in sys.argv[1:]:
    d = json.load(open(os.path.join(AQUI, f"tome-{p}-dados.json"), encoding="utf-8"))
    open(os.path.join(PASTA, f"tome-{p}.md"), "w", encoding="utf-8").write(estudo(d))
    open(os.path.join(AQUI, f"tome-{p}-analise.md"), "w", encoding="utf-8").write(analise(d))
    print(p, len(d["linhas"]), "linhas")

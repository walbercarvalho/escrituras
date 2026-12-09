"""Compara, por unidade, as palavras ge'ez com ወ conjunção e os "e"/"nem" do português.
Só sinal: ainda há ወ da raiz fora da lista e "e" de números. Uso: contar_e.py CAP [CAP...]"""
import json, re, sys, pathlib
T = pathlib.Path(__file__).parent.parent
# palavras em que o ወ é da raiz (filho, gerar, sair, dar, descer, cair, entrar...), quando não vêm com outro ወ antes
RAIZ = ("ወልድ", "ወልደ", "ወለድ", "ወለደ", "ወለት", "ወለተ", "ወልዳ", "ወልዱ", "ወፅአ", "ወፅኡ", "ወሀበ", "ወሀብ", "ወረደ", "ወረዱ", "ወድቀ", "ወደየ", "ወፈጡ", "ወርኅ", "ወርኀ", "ወይን", "ወይነ")
for c in map(int, sys.argv[1:]):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = [w for w in re.split(r"[ ፡።]+", r["geez"]) if w]
        nw = sum(1 for w in ws if w.startswith("ወ") and not w.startswith(RAIZ))
        ne = len(re.findall(r"(?<!\w)(?:[eE]|nem|Nem)(?!\w)", r["portugues"]))
        if nw > ne:
            print(r["unidade"], "ወ", nw, "e", ne)

"""Leva ao jubileus-01.md (mantido à mão) as trocas aplicadas aos dados do capítulo 1."""
import json, pathlib
AQUI = pathlib.Path(__file__).parent
md = AQUI.parents[2] / "jubileus-01.md"
t = md.read_text(encoding="utf-8")
falta = []
for a in json.loads((AQUI / "aplicadas.json").read_text(encoding="utf-8")):
    if a["cap"] != "01":
        continue
    n = t.count(a["antigo"])
    if n == 1:
        t = t.replace(a["antigo"], a["novo"])
    else:
        falta.append((a["indice"], a["unidade"], a["campo"], n))
md.write_text(t, encoding="utf-8")
print("não aplicadas no md:", falta)

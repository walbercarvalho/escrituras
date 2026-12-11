# Monta enoque-NN.md: ge'ez da fonte de trabalho + português e notas de capNN/dados.json.
import io, json, sys, os
n = int(sys.argv[1]); base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cap = os.path.join(base, "cap%02d" % n)
d = json.load(io.open(os.path.join(cap, "dados.json"), encoding="utf-8"))
V = {}
for l in io.open(os.path.join(base, "fonte", "henoch-%03d.txt" % n), encoding="utf-8").read().splitlines():
    if "\t" in l:
        k, t = l.split("\t", 1); V[k] = t
assert list(V) == list(d["versiculos"]), "versículos diferentes da fonte"
out = ["# መጽሐፈ ሄኖክ (Livro de Henok; 1 Enoque)", "",
       "Capítulo: %d." % n,
       "Texto-base: ge'ez de Dillmann 1851 (Liber Henoch aethiopice), conferido na imagem do impresso; transcrição de HaCohen com trocas registradas em _trabalho.",
       "Data: %s." % d["data"], "Estado: %s." % d["estado"],
       "Comparação: primeiro português escrito do ge'ez antes de abrir o apoio (Knibb); diferenças do primeiro rascunho em _trabalho/cap%02d/primeiro-rascunho.json." % n,
       "Formato: ge'ez acima do português; palavras acrescentadas em colchetes; [?] remete às notas e à revisão futura.", ""]
for k, v in d["versiculos"].items():
    out += ["## %s" % k, "", V[k], "", v["pt"], ""]
    out += [" ".join("[Nota %s](#%s)" % (i, i.lower()) for i in v["notas"]), ""]
out += ["## Notas do capítulo", ""]
for nt in d["notas"]:
    out += ['<a id="%s"></a>' % nt["id"].lower(), "", "### %s: %s" % (nt["id"], nt["titulo"]), "", nt["texto"], ""]
out += ["## Termos enviados ao glossário", ""] + ["- " + t for t in d["termos_glossario"]] + [""]
s = "\n".join(out)
assert "\u2014" not in s, "travessão longo"
dest = os.path.join(os.path.dirname(base), "enoque-%02d.md" % n)
io.open(dest, "w", encoding="utf-8", newline="\n").write(s)
print("ok", dest.encode("ascii", "replace").decode(), len(d["versiculos"]), "versiculos", len(d["notas"]), "notas")

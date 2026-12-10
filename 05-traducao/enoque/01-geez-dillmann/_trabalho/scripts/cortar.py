# Corta o TXT de HaCohen de cada capítulo nos inícios de versículo de mapa.json (numeração da
# margem de Dillmann 1851) e grava fonte/henoch-NNN.txt, um versículo por linha: N<TAB>texto.
# Não troca letra nenhuma: só junta em um espaço os espaços e quebras de linha de dentro do versículo.
# Uso: python -I cortar.py
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen

M = json.load(open(os.path.join(AQUI, "..", "mapa.json"), encoding="utf-8"))
SAIDA = os.path.join(AQUI, "..", "fonte")
os.makedirs(SAIDA, exist_ok=True)
total = 0
for r in M:
    t, tk = hacohen.tokens(r["cap"])
    ini = [0] + [tk[v["palavra"]][0] for v in r["versos"][1:]] + [len(t)]
    linhas = []
    for k, v in enumerate(r["versos"]):
        linhas.append("%d\t%s\n" % (v["v"], " ".join(t[ini[k]:ini[k + 1]].split())))
    open(os.path.join(SAIDA, "henoch-%03d.txt" % r["cap"]), "w", encoding="utf-8", newline="\n").writelines(linhas)
    total += len(linhas)
print("capítulos:", len(M), "versículos:", total)

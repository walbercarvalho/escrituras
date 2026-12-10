# Corta o TXT de HaCohen de cada capítulo nos inícios de versículo de mapa.json (numeração da
# margem de Dillmann 1851) e grava fonte/henoch-NNN.txt, um versículo por linha: N<TAB>texto.
# Letras: só as trocas conferidas na imagem (scripts/trocas.py: etapa 4, 87 trocas); de resto o texto
# é o de HaCohen, com os espaços e quebras de linha de dentro do versículo juntados em um espaço.
# Uso: python -I cortar.py
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen, trocas

M = json.load(open(os.path.join(AQUI, "..", "mapa.json"), encoding="utf-8"))
SAIDA = os.path.join(AQUI, "..", "fonte")
os.makedirs(SAIDA, exist_ok=True)
total = n_trocas = 0
for r in M:
    t, tk = hacohen.tokens(r["cap"])
    ini = [0] + [tk[v["palavra"]][0] for v in r["versos"][1:]] + [len(t)]
    ts = trocas.trocas(r["cap"], t)
    linhas, usadas = [], []
    for k, v in enumerate(r["versos"]):
        txt, u = trocas.aplicar(t, ts, ini[k], ini[k + 1])
        usadas += u
        linhas.append("%d\t%s\n" % (v["v"], " ".join(txt.split())))
    assert len(usadas) == len(ts), (r["cap"], usadas, ts)
    n_trocas += len(usadas)
    open(os.path.join(SAIDA, "henoch-%03d.txt" % r["cap"]), "w", encoding="utf-8", newline="\n").writelines(linhas)
    total += len(linhas)
print("capitulos:", len(M), "versiculos:", total, "trocas:", n_trocas)

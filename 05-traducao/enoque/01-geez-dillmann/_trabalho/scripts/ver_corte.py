# Depuração: mostra as linhas em torno do ponto previsto do fim de um capítulo e monta o recorte.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import mapear, mosaico, hacohen
pag, lin, cap = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
L = list(mapear.linhas_corridas())
i = [k for k, l in enumerate(L) if (l["pag"], l["lin"]) == (pag, lin)][0]
alvo = len(hacohen.tokens(cap)[1]) + 2
tot = 0
crops = []
for l in L[i:i + 200]:
    tot += len(l["seps"])
    if alvo - 14 <= tot <= alvo + 14:
        off = [(x - l["col"][0] - l["recuo"], t) for x, t in l["seps"]]
        print(l["pag"], l["lin"], l["recuo"], l["col"][1] - l["x_fim"], tot, off[:3])
        crops.append({"pdf": "dillmann", "pag": l["pag"], "clip": [30, l["y"][0] / 4 - 2, 570, l["y"][1] / 4 + 2],
                      "rotulo": "%d/%d" % (l["pag"], l["lin"])})
    if tot > alvo + 14:
        break
print(mosaico.montar(crops, os.path.join(AQUI, "..", "img", "corte.png"), zoom=1.6))

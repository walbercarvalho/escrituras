# Empilha as linhas de uma página de Dillmann, com o índice da linha (o mesmo de paginas.json e
# de mapa.json) e a tinta da margem, para achar cabeçalhos e números de versículo.
# Uso: python -I linhas_pag.py PAG [lin_ini lin_fim] -> img/tPAG.png
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import mosaico

P = {p["pag"]: p for p in json.load(open(os.path.join(AQUI, "..", "paginas.json"), encoding="utf-8"))}
pag = int(sys.argv[1])
ls = P[pag]["linhas"]
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(ls) - 1
Z = 4  # paginas.json mede em pixels a 4x; o recorte é em pontos
x0, x1 = P[pag]["col"]
lista = [{"pdf": "dillmann", "pag": pag,
          "clip": [(x0 - 130) / Z, ls[i]["y"][0] / Z - 2, (x1 + 130) / Z, ls[i]["y"][1] / Z + 2],
          "rotulo": f"{i} m{ls[i]['margem']}/{ls[i]['margem_d']}"} for i in range(a, b + 1)]
print(mosaico.montar(lista, os.path.join(AQUI, "..", "img", f"t{pag}.png"), zoom=2.0))

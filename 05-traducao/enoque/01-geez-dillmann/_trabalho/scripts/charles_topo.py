# Empilha o bloco de texto (sem o aparato) de páginas de Charles 1906, para ler os números
# de versículo e de capítulo na imagem. Uso: python -I charles_topo.py SAIDA FRAC PAG [PAG ...]
# FRAC: fração da altura da página a mostrar a partir do topo (ex.: 0.6).
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import mosaico
saida, frac = sys.argv[1], float(sys.argv[2])
lista = [{"pdf": "charles", "pag": int(p), "clip": [20, 20, 425, 20 + 535 * frac], "rotulo": "C%s" % p}
         for p in sys.argv[3:]]
print(mosaico.montar(lista, os.path.join(AQUI, "..", "img", saida), zoom=1.9, rotulo_w=30))

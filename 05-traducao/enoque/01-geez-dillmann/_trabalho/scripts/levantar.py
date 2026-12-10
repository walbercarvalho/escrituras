# Analisa todas as páginas de Dillmann e grava paginas.json (linhas, margem, separadores).
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagina
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paginas.json")
ini, fim = int(sys.argv[1]), int(sys.argv[2])
res = []
for p in range(ini, fim + 1):
    try:
        r = pagina.analisar(p)
    except Exception as e:
        r = {"pag": p, "erro": str(e)}
    res.append(r)
    n = len(r.get("linhas", []))
    nc = sum(1 for l in r.get("linhas", []) for s in l["seps"] if s[1] in ("c", "cc"))
    print(p, n, nc, r.get("col"))
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)

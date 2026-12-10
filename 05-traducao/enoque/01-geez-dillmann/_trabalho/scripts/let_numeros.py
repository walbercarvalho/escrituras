# Compara os números de versículo da LET (Jerabek, capítulos 1 a 7) com os cortes pela margem de
# Dillmann (mapa.json). A LET e HaCohen são a mesma digitação: as palavras são contadas em ordem.
# Uso: python -I let_numeros.py -> let-numeros.md
import sys, os, re, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen
LET = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/let-jerabek/Book_1_gi%d.html"
M = {r["cap"]: r for r in json.load(open(os.path.join(AQUI, "..", "mapa.json"), encoding="utf-8"))}
out = ["# Números de versículo da LET x margem de Dillmann, capítulos 1 a 7", "",
       "| cap. | número LET | palavra (índice em HaCohen) | versículo de Dillmann que começa aí |", "|---:|---|---|---|"]
for cap in range(1, 8):
    h = open(LET % cap, encoding="utf-8").read()
    corpo = h[h.index("</h3>") + 5:]
    pecas = re.split(r"<b>([^<]*)</b>", re.sub(r"</?p>", " ", corpo))
    t, tk = hacohen.tokens(cap)
    pal = [t[a:b] for a, b, s in tk]
    inicio = {v["palavra"]: v["v"] for v in M[cap]["versos"]}
    n = 0
    for k, p in enumerate(pecas):
        if k % 2 == 1:
            dv = inicio.get(n, "nenhum")
            out.append("| %d | %s | %s (%d) | %s |" % (cap, p, pal[n] if n < len(pal) else "-", n, dv))
        else:
            n += len(re.findall(r"[^\s፡።፣፤፥፦፧፨]+", re.sub(r"<[^>]+>", " ", p)))
    out.append("| %d | total de palavras LET %d, HaCohen %d | | |" % (cap, n, len(pal)))
open(os.path.join(AQUI, "..", "let-numeros.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")

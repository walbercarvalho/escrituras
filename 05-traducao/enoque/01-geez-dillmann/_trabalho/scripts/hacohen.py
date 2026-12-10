# Lê o TXT de HaCohen de cada capítulo e o divide em palavras com a pontuação que as segue.
import os, re
BASE = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/hacohen-dillmann-1851/"
PONT = "፡።፣፤፥፦፧፨"

def texto(cap):
    return open(os.path.join(BASE, "henoch-%03d-geez.txt" % cap), encoding="utf-8").read()

def tokens(cap):
    """Lista de (inicio, fim) de cada palavra no texto, mais o sinal que a fecha."""
    t = texto(cap)
    out = []
    for m in re.finditer(r"[^\s%s]+" % PONT, t):
        out.append([m.start(), m.end()])
    # sinal depois da palavra
    for i, (a, b) in enumerate(out):
        prox = out[i + 1][0] if i + 1 < len(out) else len(t)
        sinal = "".join(ch for ch in t[b:prox] if ch in PONT)
        out[i].append(sinal)
    return t, out

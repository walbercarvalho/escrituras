# Acha páginas do Leslau 1987 pela camada de texto (OCR ruim): procura glosas inglesas.
# Uso: python -I achar_leslau.py "rótulo=glosa1|glosa2" ...  -> lista PDF/p. impressa com o número de acertos
import sys, re
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
d = fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf")
T = [d[i].get_text().lower() for i in range(len(d))]
for arg in sys.argv[1:]:
    rot, _, gl = arg.partition("=")
    pats = [g.lower() for g in gl.split("|")]
    hits = []
    for i in range(52, len(T)):
        n = sum(T[i].count(p) for p in pats)
        if n: hits.append((n, i + 1))
    hits.sort(reverse=True)
    print(rot, " ".join(f"PDF{p}/p.{p-52}({n})" for n, p in hits[:6]))

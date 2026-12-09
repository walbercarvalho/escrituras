import sys, re
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
from pathlib import Path
pdf = fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf")
out = []
for termo in sys.argv[1:]:
    hits = []
    for i in range(52, len(pdf)):
        t = pdf[i].get_text()
        if termo in t:
            hits.append(f"PDF{i+1}/p.{i+1-52}")
    out.append(f"{termo}: {' '.join(hits[:40])}")
Path(__file__).with_name("achar-leslau.txt").write_text("\n".join(out) + "\n", encoding="utf-8")

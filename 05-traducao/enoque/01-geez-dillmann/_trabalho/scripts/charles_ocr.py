# Lê a camada de texto (OCR do archive.org) de Charles 1906 e lista, por página,
# o cabeçalho e os números no início de linha (versículos) antes do aparato.
# Resultado só indicativo: os casos duvidosos são conferidos na imagem.
import sys, os, re, json
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
PDF = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "charles-ocr.json")
d = fitz.open(PDF)
res = []
for n in range(len(d)):
    pg = d[n]
    blocos = pg.get_text("dict")["blocks"]
    linhas = []
    for b in blocos:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"])
            y = l["bbox"][1]
            x = l["bbox"][0]
            sz = max((s["size"] for s in l["spans"]), default=0)
            linhas.append((round(y, 1), round(x, 1), round(sz, 1), t))
    linhas.sort()
    ge = sum(1 for *_, t in linhas for ch in t if "\u1200" <= ch <= "\u137f")
    res.append({"pdf": n + 1, "geez": ge, "linhas": linhas})
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(len(res))

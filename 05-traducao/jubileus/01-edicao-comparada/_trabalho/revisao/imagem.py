"""Renderiza páginas de PDF em PNG, em metades, para leitura ampliada.

Uso: python -X utf8 imagem.py FONTE PASTA_SAIDA PAGINA_PDF [PAGINA_PDF ...]
FONTE: csco510 (texto etíope e aparato; PDF = página impressa + 17)
       csco511 (tradução inglesa; PDF = página impressa + 37)
       leslau  (dicionário; PDF = página impressa + 52; cortado em colunas)
Saída: FONTE-PDFnnn-a.png e -b.png (metade de cima e de baixo, ou coluna esquerda e direita no Leslau).
"""
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz

BASE = r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/"
PDFS = {
    "csco510": "James C VanderKam The Book of Jubilees A Critical Text.pdf",
    "csco511": "1e0e5eb98935c3b2ad5ca1b27e381c27.pdf",
    "leslau": "Leslau - Comparative Dictionary of Geʿez (1987).pdf",
}

fonte, outdir = sys.argv[1], sys.argv[2]
pdf = fitz.open(BASE + PDFS[fonte])
for p in sys.argv[3:]:
    pg = pdf[int(p) - 1]
    r = pg.rect
    if fonte == "leslau":
        partes = [fitz.Rect(r.x0, r.y0, r.x0 + r.width / 2, r.y1), fitz.Rect(r.x0 + r.width / 2, r.y0, r.x1, r.y1)]
    else:
        partes = [fitz.Rect(r.x0, r.y0, r.x1, r.y0 + r.height * 0.55), fitz.Rect(r.x0, r.y0 + r.height * 0.45, r.x1, r.y1)]
    for k, clip in enumerate(partes):
        nome = f"{outdir}/{fonte}-PDF{p}-{'ab'[k]}.png"
        pg.get_pixmap(matrix=fitz.Matrix(2.4, 2.4), clip=clip).save(nome)
        print(nome)

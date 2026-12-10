# Monta uma imagem com vários recortes de página empilhados, cada um com um rótulo,
# para conferir de uma vez os números da margem ou os versículos de Charles.
# Uso (de outro script): mosaico.montar(lista, saida, largura_pt, zoom)
# lista: [{"pdf": "dillmann"|"charles", "pag": n, "clip": [x0, y0, x1, y1] em pontos, "rotulo": "..."}]
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
BASE = r"C:/Claude/Projetos/Escrituras/01-fontes/geez-enoque/"
PDF = {"dillmann": "Dillmann 1851 - Liber Henoch aethiopice.pdf",
       "charles": "Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf"}
_docs = {}

def _doc(q):
    if q not in _docs:
        _docs[q] = fitz.open(BASE + PDF[q])
    return _docs[q]

def montar(lista, saida, largura=None, zoom=2.0, rotulo_w=70):
    larg = max(c["clip"][2] - c["clip"][0] for c in lista) if largura is None else largura
    alt = sum(c["clip"][3] - c["clip"][1] + 4 for c in lista)
    out = fitz.open()
    pg = out.new_page(width=larg + rotulo_w, height=alt)
    y = 0
    for c in lista:
        x0, y0, x1, y1 = c["clip"]
        h = y1 - y0
        r = fitz.Rect(rotulo_w, y, rotulo_w + (x1 - x0), y + h)
        pg.show_pdf_page(r, _doc(c["pdf"]), c["pag"] - 1, clip=fitz.Rect(x0, y0, x1, y1))
        pg.insert_text((2, y + min(h, 14) - 2), c["rotulo"], fontsize=8, color=(0.8, 0, 0))
        pg.draw_line((0, y + h + 2), (larg + rotulo_w, y + h + 2), color=(0.6, 0.6, 1), width=0.5)
        y += h + 4
    pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    pix.save(saida)
    return saida, pix.width, pix.height

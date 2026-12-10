# Mosaicos de conferência: para cada versículo, a linha impressa de Dillmann (com o número da
# margem), um traço vermelho no ponto de corte e, embaixo, em ge'ez, a última palavra do versículo
# anterior e as primeiras palavras do versículo segundo o corte em HaCohen.
# Uso: python -I conferir.py [cap_ini cap_fim] -> img/conf-NNN.png
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf as fitz
import hacohen, mosaico
FONTE = r"C:/Windows/Fonts/ebrima.ttf"
M = json.load(open(os.path.join(AQUI, "..", "mapa.json"), encoding="utf-8"))
POR_IMAGEM = int(os.environ.get("POR_IMAGEM", "24"))

def linhas_de(cap_ini, cap_fim, so=None):
    rows = []
    for r in M:
        c = r["cap"]
        if not (cap_ini <= c <= cap_fim):
            continue
        t, tk = hacohen.tokens(c)
        for k, v in enumerate(r["versos"]):
            if so and (c, v["v"]) not in so:
                continue
            p = v["palavra"]
            if p is None:
                txt = "?"
            else:
                ant = t[tk[p - 1][0]:tk[p - 1][1]] if p > 0 else ""
                ini = " ".join(t[a:b] for a, b, s in tk[p:p + 3])
                txt = ant + "  |  " + ini
            rows.append({"cap": c, "v": v["v"], "pag": v["pag"], "y": v["y"], "x": v["x_corte"],
                         "txt": txt, "como": v["como"]})
    return rows

def desenhar(rows, saida):
    larg, rot = 560, 60
    alt = sum(16 + 14 + 3 for _ in rows) + 4
    out = fitz.open()
    pg = out.new_page(width=larg + rot, height=alt)
    y = 2
    for r in rows:
        y0, y1 = r["y"][0] / 4 - 3, r["y"][1] / 4 + 3
        h = 16
        src = mosaico._doc("dillmann")
        clip = fitz.Rect(25, y0, 25 + larg, y1)
        dest = fitz.Rect(rot, y, rot + larg, y + h)
        pg.show_pdf_page(dest, src, r["pag"] - 1, clip=clip, keep_proportion=False)
        if r["x"] is not None:
            xx = rot + (r["x"] / 4 - 25) * larg / larg
            pg.draw_line((xx, y), (xx, y + h), color=(1, 0, 0), width=1.2)
        pg.insert_text((2, y + 11), "%d:%d" % (r["cap"], r["v"]), fontsize=9, color=(0.8, 0, 0))
        pg.insert_text((2, y + h + 11), "p%d" % r["pag"], fontsize=7, color=(0.4, 0.4, 0.4))
        pg.insert_text((rot, y + h + 11), r["txt"], fontsize=10, fontname="ebr", fontfile=FONTE, color=(0, 0, 0.6))
        y += h + 14 + 3
    pg.get_pixmap(matrix=fitz.Matrix(1.6, 1.6)).save(saida)

if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    # SO=arquivo.json (lista com cap e v) limita aos versículos listados, como os de correcoes.json
    so = {(c["cap"], c["v"]) for c in json.load(open(os.environ["SO"], encoding="utf-8"))} if os.environ.get("SO") else None
    rows = linhas_de(a, b, so)
    for k in range(0, len(rows), POR_IMAGEM):
        parte = rows[k:k + POR_IMAGEM]
        nome = os.path.join(AQUI, "..", "img", "conf-%03d-%d-%d.png" % (k // POR_IMAGEM, parte[0]["cap"], parte[0]["v"]))
        desenhar(parte, nome)
        print(nome)

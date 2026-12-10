"""Extrai as linhas aramaicas de uma página da Study Edition, caractere a caractere.

Uso: python -I extrair_linhas.py <pdf_index_0based> <saida.txt>
Agrupa os caracteres por linha (coordenada y), ordena da direita para a esquerda
e espelha os colchetes, como na etapa 3 (DIARIO 10/12/2026).
"""
import sys, io
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz

PDF = r"C:/Claude/Projetos/Escrituras/01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf"
ESPELHO = str.maketrans("[](){}<>‹›", "][)(}{><›‹")


def heb(c):
    return "\u0590" <= c <= "\u05ff"


def linhas(pno):
    pg = fitz.open(PDF)[pno]
    chars = []
    for b in pg.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                for ch in s["chars"]:
                    x0, y0, x1, y1 = ch["bbox"]
                    chars.append(((y0 + y1) / 2, x0, x1, ch["c"], s["size"]))
    chars.sort()
    grupos = []
    for c in chars:
        if grupos and abs(grupos[-1][0] - c[0]) < 3.5:
            grupos[-1][1].append(c)
        else:
            grupos.append([c[0], [c]])
    out = []
    for y, cs in grupos:
        texto = "".join(c[3] for c in sorted(cs, key=lambda c: c[1]))
        if any(heb(c[3]) for c in cs):
            cs = sorted(cs, key=lambda c: -c[2])
            s, ultimo = [], None
            for c in cs:
                if ultimo is not None and ultimo - c[2] > 1.2 and s and s[-1] != " ":
                    s.append(" ")
                s.append(c[3] if c[3] != " " else " ")
                ultimo = c[1]
            texto = "".join(s).translate(ESPELHO)
        out.append(f"{y:7.1f}\t{texto}")
    return out


if __name__ == "__main__":
    pno, saida = int(sys.argv[1]), sys.argv[2]
    io.open(saida, "w", encoding="utf-8").write("\n".join(linhas(pno)) + "\n")

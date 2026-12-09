"""Página PDF onde começa cada capítulo (N:1) no CSCO510 e no CSCO511, pela camada de texto."""
import sys, re, json
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
base = r"C:/Claude/Projetos/Escrituras/01-fontes/"
import glob
def achar(nome):
    return [p for p in glob.glob(base + "**/" + nome, recursive=True)][0]
out = {}
for rot, nome in (("csco510", "James C VanderKam The Book of Jubilees A Critical Text.pdf"), ("csco511", "1e0e5eb98935c3b2ad5ca1b27e381c27.pdf")):
    doc = fitz.open(achar(nome))
    ini = {}
    for i, pg in enumerate(doc):
        t = pg.get_text()
        for m in re.finditer(r"(?<![\d:])(\d{1,2}):1(?!\d)", t):
            c = int(m.group(1))
            if 1 <= c <= 50 and c not in ini and (rot == "csco510" and i >= 17 or rot == "csco511" and i >= 37):
                ini[c] = i + 1
    out[rot] = {c: ini.get(c) for c in range(1, 51)}
open("paginas-cap.json", "w", encoding="utf-8").write(json.dumps(out, indent=1))
for c in range(1, 51):
    print(c, out["csco510"][c], out["csco511"][c])

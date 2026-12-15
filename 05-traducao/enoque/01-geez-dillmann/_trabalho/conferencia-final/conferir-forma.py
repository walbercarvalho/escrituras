"""Etapa 12: conferência final das regras de forma de 1 Enoque em ge'ez. Grava rel12.txt (UTF-8)."""
import json, re, sys, pathlib, collections
R = pathlib.Path("C:/Claude/Projetos/Escrituras")
sys.path.insert(0, str(R / "ferramentas/leitura-fluida"))
from gerar import Nomes
B = R / "05-traducao/enoque/01-geez-dillmann"; W = B / "_trabalho"
N = Nomes(R / "ferramentas/leitura-fluida/nomes/enoque-geez.tsv")
ET = re.compile(r"[\u1200-\u137F]")
out = []; P = out.append
caps = {}
for c in range(1, 109):
    d = json.loads((W / f"cap{c:02d}/dados.json").read_text(encoding="utf-8"))
    fon = {}
    for l in (W / "fonte" / f"henoch-{c:03d}.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            k, t = l.split("\t", 1); fon[k] = t
    caps[c] = (d, fon)
# A. primeira ocorrência no livro com (ge'ez, ...); glosa repetida depois
vistos = {}; semglosa = []; repet = []
for c, (d, fon) in caps.items():
    for v, x in d["versiculos"].items():
        pt = x["pt"]
        for m in N.rx.finditer(pt):
            k = m.group(1); l = N.linha_de(k, c, pt[m.end():])
            if not l: continue
            par = re.match(r"\]?\s*\(([^()]*)\)", pt[m.end():])
            glosa = par and ET.search(par.group(1))
            if k not in vistos:
                vistos[k] = f"{c}:{v}"
                if not glosa: semglosa.append(f"{c}:{v}\t{k}\t{l['orig']}")
                elif l["orig"] not in par.group(1): semglosa.append(f"{c}:{v}\t{k}\tglosa com outro ge'ez: {par.group(1)} / tabela {l['orig']}")
            elif glosa:
                repet.append(f"{c}:{v}\t{k}\t({par.group(1)})\tprimeira em {vistos[k]}")
P(f"A1. Nomes da tabela sem glosa ge'ez na primeira ocorrência do livro: {len(semglosa)}"); out += semglosa
P(f"A2. Glosa ge'ez repetida depois da primeira ocorrência: {len(repet)}"); out += repet
nunca = [k for k in N.t if k not in vistos]
P(f"A3. Formas da tabela que não aparecem no texto: {len(nunca)}"); out += nunca
# B. ge'ez da tabela na fonte sem a forma no português
falta = []
for k, ls in N.t.items():
    for l in ls:
        o = l["orig"]
        if not o: continue
        for c, (d, fon) in caps.items():
            for v, t in fon.items():
                n_g = sum(1 for w in t.split(" ፡ ") if o in w.strip(" ።፤፥፦"))
                if not n_g: continue
                n_p = len(re.findall(r"(?<![\w’])" + re.escape(k) + r"(?![\w])", d["versiculos"][v]["pt"]))
                if n_p < n_g: falta.append(f"{c}:{v}\t{k}\t{o}\tge'ez {n_g}, português {n_p}")
P(f"B. Versículos com o ge'ez de um nome da tabela mais vezes do que a forma no português: {len(falta)}"); out += falta
# C. palavras com maiúscula fora do início de frase que não estão na tabela
cont = collections.Counter(); onde = {}
for c, (d, fon) in caps.items():
    for v, x in d["versiculos"].items():
        pt = re.sub(r"\([^()]*\)", "", x["pt"])
        for m in re.finditer(r"(?<![.:;!?\[\(\"«] )(?<!^)\b([A-ZÁÉÍÓÚÂÊÔÃÕÇ][\w’]+)", pt):
            w = m.group(1)
            if m.start() < 2 or w in N.t: continue
            if re.match(r"[.:;!?]\s*$", pt[:m.start()][-3:]): continue
            cont[w] += 1; onde.setdefault(w, f"{c}:{v}")
P(f"C. Palavras com maiúscula no meio da frase fora da tabela de nomes: {len(cont)}")
out += [f"{w}\t{n}\t{onde[w]}" for w, n in cont.most_common()]
(pathlib.Path(__file__).parent / "relatorio-forma.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(semglosa), len(repet), len(nunca), len(falta), len(cont))

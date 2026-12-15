"""Etapa 12: aplica a F94 (nome com ge'ez e sentido entre parênteses na primeira ocorrência do livro) e volta
Teguhan onde o texto tinha Vigilantes (glossário). Uso: python -I fix12.py [go]."""
import json, re, sys, pathlib
GO = sys.argv[1:] == ["go"]
R = pathlib.Path("C:/Claude/Projetos/Escrituras"); W = R / "05-traducao/enoque/01-geez-dillmann/_trabalho"
TSV = R / "ferramentas/leitura-fluida/nomes/enoque-geez.tsv"
t = TSV.read_text(encoding="utf-8")
for f, p, o in [("Matusala", "Matusalém", "ማቱሳላ"), ("Siol", "Xeol", "ሲኦል"), ("Abel", "Abel", "አቤል")]:
    if not re.search(r"^" + f + "\t", t, re.M):
        t = t.rstrip("\n") + "\n" + "\t".join([f, p, o, "", "", ""]) + "\n"
if GO: TSV.write_text(t, encoding="utf-8", newline="")
sys.path.insert(0, str(R / "ferramentas/leitura-fluida")); from gerar import Nomes
import tempfile; tmp = pathlib.Path(tempfile.gettempdir()) / "enoque-geez-e12.tsv"; tmp.write_text(t, encoding="utf-8")
N = Nomes(tmp)
ET = re.compile(r"[\u1200-\u137F]")
TEG = {(10, "7"): [("mataram [?] os Vigilantes", "mataram [?] os Teguhan")],
       (10, "9"): [("os filhos dos Vigilantes", "os filhos dos Teguhan")],
       (10, "15"): [("deles, dos Vigilantes,", "deles, dos Teguhan,")],
       (91, "15"): [("será feito dos Vigilantes,", "será feito dos Teguhan,")]}
NOT = {(10, "E10-N03"): [("mataram os Vigilantes;", "mataram os Teguhan;")],
       (91, "E91-N03"): [("e será feito dos Vigilantes,", "e será feito dos Teguhan,")]}
log = ["unidade\tforma\tmudança"]; vistos = set()
for c in range(1, 109):
    p = W / f"cap{c:02d}/dados.json"; d = json.loads(p.read_text(encoding="utf-8")); mudou = False
    for (cc, v), L in TEG.items():
        if cc != c: continue
        for a, b in L:
            s = d["versiculos"][v]["pt"]; assert s.count(a) == 1, (c, v, a)
            d["versiculos"][v]["pt"] = s.replace(a, b); log.append(f"{c}:{v}\tTeguhan\tVigilantes -> Teguhan (glossário)"); mudou = True
    for (cc, i), L in NOT.items():
        if cc != c: continue
        n = [x for x in d["notas"] if x["id"] == i][0]
        for a, b in L:
            assert n["texto"].count(a) == 1, (i, a); n["texto"] = n["texto"].replace(a, b); mudou = True
    for v, x in d["versiculos"].items():
        pt = x["pt"]; ins = []
        for m in N.rx.finditer(pt):
            k = m.group(1); l = N.linha_de(k, c, pt[m.end():])
            if not l or k in vistos: continue
            vistos.add(k)
            par = re.match(r"(\]?)\s*\(([^()]*)\)", pt[m.end():])
            g = l["orig"].split(" / ")[-1]
            if par and ET.search(par.group(2)): continue
            glosa = g if l["pt"] == k else f"{g}, {l['pt']}"
            if par:
                ins.append((m.end() + par.start(2), m.end() + par.end(2), glosa, k, f"({par.group(2)}) -> ({glosa})"))
            else:
                fim = m.end() + (1 if pt[m.end():].startswith("]") else 0)
                ins.append((fim, fim, " (" + glosa + ")", k, f"+ ({glosa})"))
        for a, b, txt, k, lg in reversed(ins):
            pt = pt[:a] + txt + pt[b:]; log.append(f"{c}:{v}\t{k}\t{lg}")
        if ins: x["pt"] = pt; mudou = True
    if mudou and GO:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
out = W / "conferencia-final"; 
if GO: out.mkdir(exist_ok=True); (out / "f94-aplicados.tsv").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n")
pathlib.Path(__file__).parent.joinpath("f94-ensaio.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
print(len(log) - 1)

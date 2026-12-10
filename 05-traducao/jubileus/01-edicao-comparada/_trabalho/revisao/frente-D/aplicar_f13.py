"""F57: põe no texto de estudo o nome tradicional entre parênteses na primeira ocorrência do livro de cada
forma da tabela de nomes que ainda não o tem (F13). A tabela é a do leitor (ferramentas/leitura-fluida/nomes/jubileus.tsv),
lida pela mesma classe Nomes do gerador, com as regras de capítulo e as exceções. Ficam de fora os títulos e termos
(Saday, Fasika, Paska) e as formas iguais ao nome português. Grava f13-aplicados.tsv com cada inserção."""
import json, re, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
R = AQUI.parents[5]
sys.path.insert(0, str(R / "ferramentas/leitura-fluida"))
from gerar import Nomes
T = AQUI.parents[1]
N = Nomes(R / "ferramentas/leitura-fluida/nomes/jubileus.tsv")
FORA = {"Saday", "Fasika", "Paska", "Egziabher", "Amlak", "Egzio"}
vistos, feitos = set(), []
for c in range(1, 51):
    p = T / f"jubileus-{c:02d}-dados.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    mudou = False
    for r in d["registros"]:
        pt = r.get("portugues", "")
        ins = []
        for m in N.rx.finditer(pt):
            k = m.group(1)
            l = N.linha_de(k, c, pt[m.end():])
            if not l or (k, l["pt"]) in vistos:
                continue
            vistos.add((k, l["pt"]))
            if k in FORA or l["pt"] == k or re.match(r"\]?\s*\(", pt[m.end():]):
                continue
            ins.append((m.end(), f" ({l['pt']})", k))
        for pos, txt, k in reversed(ins):
            pt = pt[:pos] + txt + pt[pos:]
            feitos.append(f"{r['unidade']}\t{k}\t{txt.strip()}")
        if ins:
            r["portugues"] = pt
            mudou = True
    if mudou:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(AQUI / "f13-aplicados.tsv").write_text("unidade\tforma\tnome tradicional\n" + "\n".join(feitos) + "\n", encoding="utf-8")
print(len(feitos))

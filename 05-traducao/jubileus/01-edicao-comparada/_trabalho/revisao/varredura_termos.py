# Varredura de coerência dos termos de Jubileus (F49, frente B).
# Cruza cada forma ge'ez frequente com as palavras portuguesas dos mesmos versículos
# e lista os versículos onde a tradução dominante não aparece. É só uma lista de
# candidatos: cada item é julgado no contexto, com o Leslau quando preciso.
import json, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

W = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]

STOP = set("""a o e as os de do da dos das em no na nos nas um uma uns umas que se para por com
ao aos à às ele ela eles elas lhe lhes seu sua seus suas meu minha meus minhas teu tua teus tuas
nosso nossa nossos nossas vosso vossa vossos vossas não nem mas porque pois como quando onde
eu tu nós vós me te nos vos isto isso aquilo este esta estes estas esse essa esses essas aquele
aquela aqueles aquelas pelo pela pelos pelas num numa todo toda todos todas tudo ou já até sobre
ser foi era são é estava eram está será serão seja sejam fosse fossem""".split())

def pt_tokens(t):
    t = re.sub(r"\([^)]*\)", " ", t)            # forma tradicional entre parênteses
    t = t.replace("[?]", " ").replace("[", "").replace("]", "")
    out = set()
    for w in re.findall(r"[A-Za-zÀ-ÿ’-]+", t):
        w = w.lower().strip("-’")
        if len(w) < 3 or w in STOP:
            continue
        w = re.sub(r"(ões|ães)$", "ão", w)
        w = re.sub(r"(is)$", "l", w) if w.endswith("ais") or w.endswith("eis") else w
        w = re.sub(r"s$", "", w)
        out.add(w)
    return out

PRE = ["ወ", "ለ", "በ", "ዘ", "እም", "ከ"]
def ge_tokens(t):
    toks = [x for x in re.split(r"[\s፡።፣፤፥፦፧፨\[\]()0-9.,;:]+", t) if x]
    return toks

ge_raw = [set(ge_tokens(r["geez"])) for r in regs]
freq = Counter(w for s in ge_raw for w in s)

def key(w):
    # tira proclíticos só quando a forma restante existe sozinha no livro
    for _ in range(3):
        for p in PRE:
            if w.startswith(p) and len(w) > len(p) + 1 and freq.get(w[len(p):], 0) >= 2:
                w = w[len(p):]
                break
        else:
            return w
    return w

ge_sets = [set(key(w) for w in s) for s in ge_raw]
pt_sets = [pt_tokens(r["portugues"]) for r in regs]
gcount = Counter(k for s in ge_sets for k in s)
pcount = Counter(k for s in pt_sets for k in s)

result = []
for g, n in gcount.items():
    if n < 4:
        continue
    idx = [i for i, s in enumerate(ge_sets) if g in s]
    co = Counter(w for i in idx for w in pt_sets[i])
    best = []
    for w, c in co.items():
        dice = 2 * c / (n + pcount[w])
        if c >= 3 and dice >= 0.45:
            best.append((dice, c, w))
    if not best:
        continue
    best.sort(reverse=True)
    dice, c, w = best[0]
    faltam = [regs[i]["unidade"] for i in idx if w not in pt_sets[i]]
    outras = [(w2, c2, round(d2, 2)) for d2, c2, w2 in best[1:4]]
    if faltam:
        result.append({"geez": g, "versiculos": n, "portugues": w, "com": c, "dice": round(dice, 2),
                       "outras": outras, "sem_a_palavra": faltam})

result.sort(key=lambda x: (-x["dice"], -x["versiculos"]))
(OUT / "varredura-termos.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")

# relatório legível, com o contexto de cada versículo fora do padrão
byu = {r["unidade"]: r for r in regs}
md = ["# Varredura de coerência dos termos: candidatos\n",
      "Gerado por varredura_termos.py. Forma ge’ez (sem proclíticos) com a palavra portuguesa mais associada e os versículos onde ela não aparece. Candidatos, não erros: cada um é julgado no contexto.\n"]
for x in result:
    md.append(f"\n## {x['geez']} = {x['portugues']} ({x['com']}/{x['versiculos']}, dice {x['dice']})\n")
    if x["outras"]:
        md.append("Outras associadas: " + "; ".join(f"{a} {b} ({c})" for a, b, c in x["outras"]) + "\n")
    for u in x["sem_a_palavra"][:12]:
        md.append(f"- {u}: {byu[u]['portugues'][:260]}")
    if len(x["sem_a_palavra"]) > 12:
        md.append(f"- ... e mais {len(x['sem_a_palavra']) - 12}")
(OUT / "varredura-termos.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(regs), "versículos;", len(result), "formas com variação;",
      sum(len(x["sem_a_palavra"]) for x in result), "ocorrências fora do padrão")

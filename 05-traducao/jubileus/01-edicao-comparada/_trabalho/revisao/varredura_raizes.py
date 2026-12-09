# Varredura por raiz (F49, frente B). Cada palavra ge'ez vira o seu esqueleto de
# consoantes (a ordem vocálica da letra é descartada); cada trio contíguo de
# consoantes é tratado como raiz candidata. Do lado português, cada palavra vira
# a família dos seus cinco primeiros caracteres. Lista as raízes associadas a
# duas ou mais famílias portuguesas fortes: candidatas a "uma raiz, duas palavras"
# (L050, L066). Só candidatos; o julgamento é no contexto.
import json, re
from collections import Counter, defaultdict
from pathlib import Path

W = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]

def skel(word):
    s = []
    for ch in word:
        c = ord(ch)
        if 0x1200 <= c <= 0x137F:
            base = (c - 0x1200) // 8
            # ኰ ኲ etc. (labializadas) ficam na mesma linha da tabela; o ponto de base basta
            s.append(chr(0x1200 + base * 8))
    return "".join(s)

def windows(word):
    k = skel(word)
    return {k[i:i + 3] for i in range(len(k) - 2)} if len(k) >= 3 else set()

STOP = set("""a o e as os de do da dos das em no na nos nas um uma uns umas que se para por com
ao aos à às ele ela eles elas lhe lhes seu sua seus suas meu minha meus minhas teu tua teus tuas
nosso nossa nossos nossas vosso vossa vossos vossas não nem mas porque pois como quando onde
eu tu nós vós me te nos vos isto isso aquilo este esta estes estas esse essa esses essas aquele
aquela aqueles aquelas pelo pela pelos pelas num numa todo toda todos todas tudo ou já até sobre
ser foi era são é estava eram está será serão seja sejam fosse fossem egziabher amlak esrael""".split())

NUM = set("um dois duas três quat cinc seis sete oito nove dez onze doze treze quin deze vint trin quar cinq sess sete oite nove cent mil prim segu terc quar quin sext séti oita nona déci vigé trig quad qüin sexa sept octo nona sema jubi anos".split())
COMUNS = set()

def pt_fams(t):
    t = re.sub(r"\([^)]*\)", " ", t).replace("[?]", " ").replace("[", "").replace("]", "")
    out = {}
    for w in re.findall(r"[A-Za-zÀ-ÿ’-]+", t):
        if w[0].isupper() and w.lower() not in COMUNS:
            continue                                   # nome próprio
        w = w.lower().strip("-’")
        if len(w) < 4 or w in STOP or w[:4] in NUM:
            continue
        out.setdefault(w[:4], w)
    return out

ge = [set().union(*[windows(w) for w in re.split(r"[\s፡።፣፤፥፦፧፨]+", r["geez"]) if w] or [set()]) for r in regs]
pt = [pt_fams(r["portugues"]) for r in regs]
gc = Counter(k for s in ge for k in s)
pc = Counter(k for s in pt for k in s)

res = []
for root, n in gc.items():
    if n < 4 or n > 300:
        continue
    idx = [i for i, s in enumerate(ge) if root in s]
    co = Counter(f for i in idx for f in pt[i])
    strong = []
    for f, c in co.items():
        dice = 2 * c / (n + pc[f])
        if c >= 2 and dice >= 0.25 and c / pc[f] >= 0.6:   # a família quase só aparece com esta raiz
            ex = Counter(pt[i][f] for i in idx if f in pt[i]).most_common(3)
            vs = [regs[i]["unidade"] for i in idx if f in pt[i]]
            strong.append({"familia": f, "com": c, "dice": round(dice, 2), "exemplos": ex, "versiculos": vs})
    if len(strong) >= 2:
        strong.sort(key=lambda x: -x["com"])
        res.append({"raiz": root, "versiculos": n, "familias": strong})

# pares de famílias fortes que quase nunca estão no mesmo versículo: candidatas a variação
vset = [None]
pares = {}
for x in res:
    fs = x["familias"]
    for a in range(len(fs)):
        for b in range(a + 1, len(fs)):
            A, B = set(fs[a]["versiculos"]), set(fs[b]["versiculos"])
            if len(A & B) <= 0.2 * min(len(A), len(B)):
                k = tuple(sorted((fs[a]["familia"], fs[b]["familia"])))
                e = pares.setdefault(k, {"par": k, "raizes": [], "exemplos": {}, "versiculos": {}})
                e["raizes"].append(x["raiz"])
                for f in (fs[a], fs[b]):
                    e["exemplos"][f["familia"]] = f["exemplos"]
                    e["versiculos"].setdefault(f["familia"], f["versiculos"])
pl = sorted(pares.values(), key=lambda e: -sum(len(v) for v in e["versiculos"].values()))
md2 = ["# Pares de palavras portuguesas para a mesma raiz ge’ez, sem coocorrência\n", "Gerado por varredura_raizes.py. Candidatos a uma raiz, duas palavras (L050, L066).\n"]
for e in pl:
    md2.append(f"\n## {e['par'][0]} / {e['par'][1]}: raízes {' '.join(e['raizes'][:6])}\n")
    for f, vs in e["versiculos"].items():
        ex = ", ".join(f"{w} {c}" for w, c in e["exemplos"][f])
        md2.append(f"- {f}: {ex}; " + " ".join(vs[:25]) + (" ..." if len(vs) > 25 else ""))
(OUT / "varredura-pares.md").write_text("\n".join(md2) + "\n", encoding="utf-8")
print(len(pl), "pares")
res.sort(key=lambda x: -sum(f["com"] for f in x["familias"]))
(OUT / "varredura-raizes.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# Varredura por raiz: uma raiz ge’ez com duas ou mais famílias portuguesas\n",
      "Gerado por varredura_raizes.py. Raiz = trio de consoantes contíguas do esqueleto da palavra. Família = cinco primeiras letras da palavra portuguesa, que quase só aparece com esta raiz. Candidatos, não erros.\n"]
for x in res:
    md.append(f"\n## {x['raiz']} ({x['versiculos']} versículos)\n")
    for f in x["familias"]:
        ex = ", ".join(f"{w} {c}" for w, c in f["exemplos"])
        md.append(f"- {f['familia']}: {f['com']} (dice {f['dice']}); {ex}; " + " ".join(f["versiculos"][:15]) + (" ..." if len(f["versiculos"]) > 15 else ""))
(OUT / "varredura-raizes.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(res), "raízes com duas ou mais famílias")

# Para cada caso (raiz em letras ge'ez, palavras portuguesas a procurar), lista os
# versículos com a raiz, a forma ge'ez achada e o trecho português, e marca qual
# palavra portuguesa aparece. Saída: conferir-raizes.md. Uso: python conferir_raiz.py
import json, re
from pathlib import Path

W = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]

def skel(word):
    return "".join(chr(0x1200 + (ord(c) - 0x1200) // 8 * 8) for c in word if 0x1200 <= ord(c) <= 0x137F)

CASOS = [
    ("ፈነወ", ["envi", "mand"]),
    ("ሐነጸ", ["constru", "edific"]),
    ("ሐዘበ", ["povo", "naç", "gente"]),
    ("ዘረአ", ["descend", "semente", "seme"]),
    ("ኀደገ", ["deix", "abandon", "remit", "perdo"]),
    ("ረከበ", ["ach", "encontr"]),
    ("ሠረወ", ["arranc", "extirp", "raiz", "raíz"]),
    ("ተመዐ", ["ira", "iro", "indign", "cóler"]),
    ("ዘመደ", ["classe", "linhag", "espéc", "parent", "famíl"]),
    ("ዐለመ", ["era", "sécul", "mundo", "etern", "sempre"]),
    ("አረወ", ["selvag", "fera", "animal", "animais"]),
    ("ጸለየ", ["or", "voto", "prece", "súplic"]),
    ("በጸዐ", ["voto", "promess"]),
    ("ኰነነ", ["julg", "govern", "juíz", "condena", "domín"]),
    ("ለከተ", ["deus", "amlak"]),
    ("ጠበሐ", ["imol", "degol", "abat", "sacrif", "mat"]),
    ("ቀተለ", ["mat", "assassin"]),
    ("ቀረበ", ["aproxim", "cheg", "perto", "ofere"]),
    ("ነገለ", ["oriente", "lado"]),
]

def ws(t):
    return re.findall(r"[A-Za-zÀ-ÿ’-]+", t.lower())

md = ["# Conferência por raiz: formas ge’ez e palavras portuguesas\n"]
for root, pts in CASOS:
    md.append(f"\n## {root}: {', '.join(pts)}\n")
    for r in regs:
        forms = [w for w in re.split(r"[\s፡።፣፤፥፦፧፨]+", r["geez"]) if root in skel(w)]
        if not forms:
            continue
        hits = sorted({w for w in ws(r["portugues"]) for p in pts if w.startswith(p)})
        md.append(f"- {r['unidade']} [{' '.join(forms)}] => {', '.join(hits) or '(nenhuma)'}")
(OUT / "conferir-raizes.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("ok")

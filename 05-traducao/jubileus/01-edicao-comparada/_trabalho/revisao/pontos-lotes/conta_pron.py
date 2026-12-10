import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
P = r"^ወ?(?:አንተ|አንቲ|አንትሙ|አንትን|አነ|ንሕነ|ውእቱ|ይእቲ|እሙንቱ|እማንቱ)(?:ኒ|ሂ)$"
com, sem = [], []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        n = sum(1 for w in ws if re.search(P, w))
        if not n: continue
        t = len(re.findall(r"\btambém\b", r["portugues"]))
        alvo = len(re.findall(r"(?:ኒ|ሂ)$", " ".join(ws).replace(" ", "\n"), re.M))  # todos os -ኒ/-ሂ da unidade
        (com if t >= alvo else sem).append(f"{r['unidade']} pron={n} todos-ኒሂ={alvo} também={t}")
(A / "conta_pron.md").write_text(f"com {len(com)}\n" + "\n".join(com) + f"\n\nsem {len(sem)}\n" + "\n".join(sem), encoding="utf-8")
print(len(com), len(sem))

import json, pathlib
A = pathlib.Path(__file__).parent
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
am = set(json.loads((A / "amostra.json").read_text(encoding="utf-8")))
pt_am = {a["unidade"] for a in ap if a["campo"] == "portugues" and a["unidade"] in am}
any_am = {a["unidade"] for a in ap if a["unidade"] in am}
fora = {a["unidade"] for a in ap if a["unidade"] not in am}
from collections import Counter
print("trocas", len(ap), Counter(a["campo"] for a in ap), Counter(a["origem"][:2] for a in ap))
print("amostra: unidades com texto mudado", len(pt_am), sorted(pt_am, key=lambda u: tuple(map(int, u.split(":")))))
print("amostra: unidades com alguma troca", len(any_am))
print("fora da amostra", sorted(fora, key=lambda u: tuple(map(int, u.split(":")))))

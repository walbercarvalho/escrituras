import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=()):
    n = len(json.loads((A / f"propostas-{c}-A.json").read_text(encoding="utf-8")))
    return [i for i in range(n) if i not in fora]
ac = {
 "06-A": tudo("06", (14, 25, 26, 27, 28, 29)),
 "07-A": tudo("07", (1, 25, 29)),
 "08-A": tudo("08", (6, 7, 11, 12)),
 "09-A": tudo("09", (7,)),
 "10-A": tudo("10", (14, 15)),
 "ajustes": [],
 "recusadas": [
  {"cap": "08-A", "indice": 6, "motivo": "ይክዑ no plural com ማያቲሁ: o sujeito (as águas, ou impessoal) não está decidido; derramam com o rio por sujeito não concorda. Fica para revisão, sem troca."},
  {"cap": "08-A", "indice": 7, "motivo": "Acompanha a recusa de 8:12 #6."},
 ],
}
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

"""Monta aceitas.json do lote 21-25 (frente A e sessão). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
# 21 #10: ወለከይደ ፡ አሰሮሙ fica pises; o literal [no] pisar já está na nota, e [no] poria entre colchetes um ለ que está no texto.
ac["21-A"] = tudo("21", fora=(10,))
# 22 #3-4: ተንሥኡ/ይትንሥኡ seguem a forma recebida (levantar-se), com [?]; foram tirados fica na nota (F37: a forma recebida só muda pelos quatro passos).
ac["22-A"] = tudo("22")
# 23 #16: -ኒ depois de pronome (E tu também) é ponto pendente para Walber; o livro varia.
ac["23-A"] = tudo("23", fora=(16,))
ac["24-A"] = tudo("24")
ac["24-S"] = tudo("24", f="S")
ac["25-A"] = tudo("25")
ac["ajustes"] = []
ac["recusadas"] = [
    {"chave": "21-A", "indice": 10, "motivo": "literal já está na nota; [no] não cabe entre colchetes porque ለ está no texto"},
    {"chave": "23-A", "indice": 16, "motivo": "-ኒ depois de pronome: ponto pendente para Walber"},
]
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

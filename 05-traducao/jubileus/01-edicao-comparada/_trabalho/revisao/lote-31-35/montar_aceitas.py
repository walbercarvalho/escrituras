"""Monta aceitas.json do lote 31-35 (frente A e sessão). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
ac["33-A"] = tudo("33")
ac["34-A"] = tudo("34")
ac["31-A"] = tudo("31")
ac["32-A"] = tudo("32")
# 35 #8: depois de negação o ወ fica nem (24:30, 24:32); 35 #2 com ajuste pelo mesmo critério.
ac["35-A"] = tudo("35", fora=(8,))
ac["ajustes"] = [{"cap": "35-A", "indice": 2, "novo": "não nos deixou faltar nem coisa alguma"}]
ac["recusadas"] = [{"chave": "35-A", "indice": 8, "motivo": "ወ depois de negação fica nem, como em 24:30 e 24:32"}]
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

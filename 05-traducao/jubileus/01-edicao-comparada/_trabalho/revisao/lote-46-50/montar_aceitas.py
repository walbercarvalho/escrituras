"""Monta aceitas.json do lote 46-50 (frente A só no capítulo 46, pela F49). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
# 46 #1: በመዋዕል ፡ አመ, nos dias em que, como 28:9 e 49:19.
ac["46-A"] = tudo("46")
ac["ajustes"] = []
ac["recusadas"] = []
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

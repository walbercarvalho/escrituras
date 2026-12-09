"""Monta aceitas.json do lote 16-20 (frente A e sessão). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=()):
    ps = json.loads((A / f"propostas-{c}-A.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
ac["16-A"] = tudo("16")
# 17: tudo; 17:8 tinha perdido o verbo pôs na tradução (5138fb3), único caso de [-os] solto no livro.
ac["17-A"] = tudo("17")
ac["18-A"] = tudo("18")
ac["19-A"] = tudo("19")
ac["20-A"] = tudo("20")
ac["ajustes"] = []
ac["recusadas"] = []
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

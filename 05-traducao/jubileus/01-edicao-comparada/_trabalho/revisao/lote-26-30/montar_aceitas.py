"""Monta aceitas.json do lote 26-30 (frente A e sessão). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
# 27 #0 e #12: ባሕቱ, Leslau bāḥəttu p.92/PDF144 (only, but, however); só em 27:6, contudo em 27:26 (como 35:6), com o porém do -ሰ.
ac["26-A"] = tudo("26")
ac["27-A"] = tudo("27")
ac["28-A"] = tudo("28")
ac["30-A"] = tudo("30")
ac["29-A"] = tudo("29")
ac["ajustes"] = [{"cap": "27-A", "indice": 5, "novo": "te abençoe, [te] faça crescer"}, {"cap": "27-A", "indice": 0, "novo": "e se ele me enviar, só então irei"}, {"cap": "27-A", "indice": 12, "novo": "e antes, porém, contudo, o nome da região [era] Luza"}]
ac["recusadas"] = []
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

"""Monta aceitas.json do lote 41-45 (frente A). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
# 41 #5 e #8 (ዝየሰ, porém) dependem da retificação de ዝየስ para ዝየሰ, feita pela F37 (retificacao-41.json).
ac["41-A"] = tudo("41")
ac["42-A"] = tudo("42")
# 43 #0: ወደየ é o verbo pôr (wadaya), com ወ da raiz; não há ወ conjunção caído.
ac["43-A"] = tudo("43", fora=(0,))
ac["44-A"] = tudo("44")
ac["45-A"] = tudo("45")
ac["ajustes"] = [
    {"cap": "43-A", "indice": 12, "novo": "e enquanto os olhos do meu irmão Benyam também estão vendo"},
]
ac["recusadas"] = [
    {"chave": "43-A", "indice": 0, "motivo": "ወደየ é o verbo pôr (Leslau wadaya), com o ወ da raiz, como ወደየ ፡ ሎሙ em 42:7 (pôs-lhes); os seis ወ contados incluem os dois da raiz, e o português já tem um e para cada ወ conjunção"},
]
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

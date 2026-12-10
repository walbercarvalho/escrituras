"""Monta aceitas.json da releitura A dos capítulos 47-50 (F55)."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=()):
    ps = json.loads((A / f"propostas-{c}-A.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
ac["47-A"] = tudo("47")  # só achados sem troca
ac["48-A"] = tudo("48")
ac["49-A"] = tudo("49")
# 50 #8 e #9: ወእመሂ ... ወእመሂ disjuntivo (seja ... seja); o livro dá ወእመኒ disjuntivo por ou, sem e (20:4, 30:7, 50:8).
ac["50-A"] = tudo("50", fora=(8, 9))
ac["ajustes"] = []
ac["recusadas"] = [
    {"chave": "50-A", "indice": 8, "motivo": "ወእመሂ ... ወእመሂ é a correlação disjuntiva (seja ... seja); o livro verte ወእመኒ disjuntivo por ou, sem e, em 20:4, 30:7 e 50:8; o português já marca a construção. Fica como ponto para Walber."},
    {"chave": "50-A", "indice": 9, "motivo": "Mesmo motivo de 50-A #8: እመሂ ... ወእመሂ, seja ... seja."},
]
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

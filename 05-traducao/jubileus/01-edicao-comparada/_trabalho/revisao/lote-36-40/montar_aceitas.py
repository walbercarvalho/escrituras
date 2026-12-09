"""Monta aceitas.json do lote 36-40 (frente A). A frente C entra depois, por montar_c.py."""
import json, pathlib
A = pathlib.Path(__file__).parent
def tudo(c, fora=(), f="A"):
    ps = json.loads((A / f"propostas-{c}-{f}.json").read_text(encoding="utf-8"))
    return [i for i, p in enumerate(ps) if i not in fora and p["antigo"]]
ac = {}
ac["36-A"] = tudo("36")
ac["37-A"] = tudo("37")
ac["38-A"] = tudo("38")
# 39 #1 e 40 #9: numeral composto (ዐሠርቱ ፡ ወሰብዐቱ) fica como número português, como doze em 30:2 e 38; ponto para Walber.
ac["39-A"] = tudo("39", fora=(1,))
# 40 #8: o ለ de ወለእለ marca o genitivo regido por በቅድመ, como በቅድሜሁ ፡ ለፈርዖን no mesmo versículo.
ac["40-A"] = tudo("40", fora=(8, 9))
ac["ajustes"] = [
    {"cap": "39-A", "indice": 4, "novo": "as que [vinham] dentre as palavras de Abreham"},
    {"cap": "40-A", "indice": 4, "novo": "que ficou para አመበለ em 40:7 até a revisão F49, que o trocou por fê-lo dominar (መበለ: dominar, como 10:6 e 19:28)"},
]
ac["recusadas"] = [
    {"chave": "39-A", "indice": 1, "motivo": "numeral composto: dez e sete fica dezessete, como doze (ዐሠርቱ ፡ ወክልኤቱ) em 30:2 e 38, mantido na revisão; a convenção dos numerais (3:17 e 5:31 têm dez e sete) vai a Walber"},
    {"chave": "40-A", "indice": 8, "motivo": "o ለ de ወለእለ marca o genitivo regido por በቅድመ (diante de ... e dos que), como በቅድሜሁ ፡ ለፈርዖን no mesmo versículo; para os que mudaria a construção"},
    {"chave": "40-A", "indice": 9, "motivo": "numeral composto, como 39:2 #1; dezoito centenas fica até Walber decidir a convenção"},
]
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})

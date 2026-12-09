"""Grava as propostas da sessão principal (S): títulos de nota com a palavra trocada (L092) e uma nota."""
import json, pathlib
A = pathlib.Path(__file__).parent
def p(u, campo, antigo, novo, motivo):
    return {"unidade": u, "frente": "S", "tipo": "nota", "campo": campo, "antigo": antigo, "novo": novo,
            "motivo": motivo, "evidencia": "aplicadas.json do lote 36-40", "confianca": "alta"}
s37 = [
    p("37:1", "nota_titulo", "irritar-se", "irar-se", "O português passou a iraram-se (ተምዐ, glossário)."),
    p("37:2", "nota_titulo", "deixar", "abandonar", "O português passou a abandonou (ኀደገ com pessoa por objeto)."),
    p("37:6", "nota_titulo", "arrancar", "extirpar", "O português e a nota têm extirpemo-lo (ሠረወ)."),
    p("37:14", "nota_titulo", "ele, por sua vez", "ele, porém", "O português passou a e ele, porém (-ሰ, F51)."),
    p("37:18", "nota", "O siríaco omite de e a cada até adversário.", "O siríaco omite de e ao amanhecer até adversário.", "O português passou a ao amanhecer."),
]
s40 = [
    p("40:7", "nota_titulo", "fazer governar", "fazer dominar", "O português passou a fê-lo dominar (መበለ)."),
    p("40:8", "nota_titulo", "Governar; amar", "Dominar; amar", "O português passou a dominou (መበለ)."),
]
for c, ps in (("37", s37), ("40", s40)):
    (A / f"propostas-{c}-S.json").write_text(json.dumps(ps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(s37), len(s40))

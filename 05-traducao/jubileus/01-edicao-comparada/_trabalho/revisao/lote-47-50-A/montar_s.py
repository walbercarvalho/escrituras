"""Grava as propostas da sessão principal (S) na releitura A de 47-50: título e nota de 49:9, que acompanham a troca do leitor A (ወ de apódose em ወይሠረው)."""
import json, pathlib
A = pathlib.Path(__file__).parent
def p(u, campo, antigo, novo, motivo, tipo="nota", evid="jubileus-49-dados.json, 49:9"):
    return {"unidade": u, "frente": "S", "tipo": tipo, "campo": campo, "antigo": antigo, "novo": novo,
            "motivo": motivo, "evidencia": evid, "confianca": "alta"}
s49 = [
    p("49:9", "nota_titulo", "desarraigado", "extirpado",
      "O título dizia desarraigado; o texto e a nota dizem seja extirpado (ሠረወ: extirpar, F51). L092."),
    p("49:9", "nota", "ይሠረው: seja extirpado (Leslau",
      "ወይሠረው: e seja extirpado; o ወ abre a apódose depois do sujeito longo (F51). ይሠረው: seja extirpado (Leslau",
      "Acompanha a troca do português (49-A #7)."),
]
(A / "propostas-49-S.json").write_text(json.dumps(s49, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(s49))

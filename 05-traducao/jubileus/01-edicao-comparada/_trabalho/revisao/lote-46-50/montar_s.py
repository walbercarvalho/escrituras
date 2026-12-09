"""Grava as propostas da sessão principal (S) no lote 46-50: o -ሰ de ወእመ ፡ አኮሰ em 46:13, que o leitor A não apontou, e o que mais aparecer na conferência."""
import json, pathlib
A = pathlib.Path(__file__).parent
def p(u, campo, antigo, novo, motivo, tipo="nota", evid="aplicadas.json do lote 46-50"):
    return {"unidade": u, "frente": "S", "tipo": tipo, "campo": campo, "antigo": antigo, "novo": novo,
            "motivo": motivo, "evidencia": evid, "confianca": "alta"}
s46 = [
    p("46:13", "portugues", "e, se não, eles também", "e, se não, porém, eles também",
      "ወእመ ፡ አኮሰ: o -ሰ de አኮሰ é a partícula porém, como ወእመሰ em 30:22 (E se, porém) e o glossário fixa (ወ + palavra com -ሰ: e ..., porém).",
      tipo="palavra caída", evid="CSCO510 p.239/PDF256, linha 8: ወእመ ፡ አኮሰ"),
]
(A / "propostas-46-S.json").write_text(json.dumps(s46, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(s46))

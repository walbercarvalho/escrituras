"""Grava as propostas da sessão principal (S): títulos de nota com a palavra trocada (L092), a nota da retificação de ዝየሰ e o objeto acrescentado de 42:7."""
import json, pathlib
A = pathlib.Path(__file__).parent
def p(u, campo, antigo, novo, motivo, tipo="nota"):
    return {"unidade": u, "frente": "S", "tipo": tipo, "campo": campo, "antigo": antigo, "novo": novo,
            "motivo": motivo, "evidencia": "aplicadas.json do lote 41-45", "confianca": "alta"}
RET = " Transcrição corrigida contra o impresso: recebido ዝየስ, impresso ዝየሰ; CSCO510 p.218/PDF235, linhas 3 e 6, ampliação a 14x: a última letra é ሰ, como a de ሰብአ na linha 5, e não ስ, como a de ተስእልኩ; lema do aparato de 41:15, -ሰ] om. 38; ዝየ é aqui (Leslau zəya p.646/PDF698, col. b), e -ሰ é a partícula porém."
s41 = [
    p("41:14", "nota", "lack, not find, miss, fail).", "lack, not find, miss, fail)." + RET, "Registra a retificação F37 de ዝየሰ."),
    p("41:15", "nota", "Pontuação: divisor de palavra no fim do versículo, como no impresso.", "Pontuação: divisor de palavra no fim do versículo, como no impresso." + RET, "Registra a retificação F37 de ዝየሰ."),
]
s42 = [
    p("42:7", "portugues", "e eles não o souberam", "e eles não [o] souberam", "ኢያእመሩ não tem sufixo de objeto (ኢያእመርዎ em 42:5 tem); o o acrescentado vai entre colchetes, como [a] odiou em 41:2.", "colchetes"),
    p("42:17", "nota_titulo", "Sem escolha difícil", "Por causa da fome", "A nota passou a explicar por causa da fome (እምቅድመ)."),
]
s43 = [
    p("43:19", "nota_titulo", "Como pai; governar", "Como pai do Faron; dominar", "O português passou a como pai do Faron e domine (መበለ)."),
]
for c, ps in (("41", s41), ("42", s42), ("43", s43)):
    (A / f"propostas-{c}-S.json").write_text(json.dumps(ps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(s41), len(s42), len(s43))

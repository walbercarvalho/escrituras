# Corrige a posição de letras impressas acima da linha na fonte de 4Q201 ii-iv,
# conferida em 10/12/2026 nas imagens ampliadas da Study Edition (PDF 425, 427)
# e na transcrição diplomática de Milik (p. 340-342 / PDF 355-357).
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "4q201-colunas-i-vi-original.txt"
t = p.read_text(encoding="utf-8")
A = "⟦acima da linha impressa: "
trocas = [
    # ii,5-6: o nun sobrelinear completa מתקימי (linha 5), não שנין (linha 6)
    ("דעליהן מתקימי\n", "דעליהן מתקימי" + A + "ן⟧\n"),
    ("שנין " + A + "ן⟧ [יעברן]", "שנין [יעברן]"),
    # iii,13: רב[נ]י está acima, entre רבני e עס[ר]תא
    ("אנון רבני עס[ר]תא", "אנון רבני " + A + "רב[נ]י⟧ עס[ר]תא"),
    ("כלהן נסבו " + A + "רב[נ]י⟧ להן]", "כלהן נסבו להן]"),
    # iii,21: ונני ימה está acima, entre שמיה e ולמכל
    ("[וב]שמיה ולמכל " + A + "ונני ימה⟧ בשר", "[וב]שמיה " + A + "ונני ימה⟧ ולמכל בשר"),
    # iv,3-4: o qof sobrelinear corrige o kaf cancelado de זי{כ}א[ל (linha 3)
    ("זי{כ} א[ל", "זי{כ}" + A + "ק⟧א[ל"),
    ("אלף " + A + "ק⟧ נחשי שמ[ש", "אלף נחשי שמ[ש"),
]
for velho, novo in trocas:
    assert t.count(velho) == 1, velho
    t = t.replace(velho, novo)
cab = t.split("\n", 1)
nota = (" Em 10/12/2026 (lote ii-vi), quatro letras ou palavras acima da linha foram"
        " recolocadas no lugar mostrado pela imagem: ii,5 (ן de מתקימין, antes em ii,6),"
        " iii,13 (רב[נ]י depois de רבני), iii,21 (ונני ימה antes de ולמכל), iv,3 (ק de"
        " זי{כ}קא[ל, antes em iv,4). Script: _trabalho/scripts/corrigir_sobrelineares.py.")
t = cab[0] + nota + "\n" + cab[1]
p.write_text(t, encoding="utf-8")
print("ok")

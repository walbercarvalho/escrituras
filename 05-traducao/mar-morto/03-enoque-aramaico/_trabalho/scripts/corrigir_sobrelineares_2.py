# Complemento de corrigir_sobrelineares.py: iii,10, o ayin escrito sobre o alef
# cancelado (Study Edition PDF 427; Milik p. 342 / PDF 357, nota a: "ayin written above aleph").
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "4q201-colunas-i-vi-original.txt"
t = p.read_text(encoding="utf-8")
A = "⟦acima da linha impressa: "
velho = "אר]בעת {א} סר לה " + A + "ע⟧ שמשי"
novo = "אר]בעת {א}" + A + "ע⟧סר לה שמשי"
assert t.count(velho) == 1
t = t.replace(velho, novo)
t = t.replace("iv,3 (ק de", "iii,10 (ע sobre o א cancelado de {א}עסר, antes depois de לה), iv,3 (ק de", 1)
t = t.replace("quatro letras ou palavras", "cinco letras ou palavras", 1)
p.write_text(t, encoding="utf-8")
print("ok")

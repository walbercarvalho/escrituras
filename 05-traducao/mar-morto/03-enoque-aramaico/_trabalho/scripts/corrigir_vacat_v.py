# Coluna v: o vacat fica no fim da linha 4 (imagem SE p. 402 / PDF 427), não no começo da 5.
import io
p = "4q201-colunas-i-vi-original.txt"
t = io.open(p, encoding="utf-8").read()
a4 = "4\t[ולמפלט] עד [עלמה ו]מנה [… על]מ[י]ה\n5\tvacat [ולרפאל"
b4 = "4\t[ולמפלט] עד [עלמה ו]מנה [… על]מ[י]ה vacat\n5\t[ולרפאל"
assert t.count(a4) == 1, t.count(a4)
t = t.replace(a4, b4)
nota = "\n- Coluna v: o vacat estava no começo da linha 5; a imagem (p. 402 / PDF 427) o mostra no fim da linha 4, e foi recolocado.\n"
t = t.rstrip("\n") + "\n" + nota
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("ok")

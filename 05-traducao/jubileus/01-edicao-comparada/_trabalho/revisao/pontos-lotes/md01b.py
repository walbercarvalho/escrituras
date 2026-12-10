"""O capítulo 1 em Markdown não sai do gerador: leva à mão as trocas F69, F70, F67, F79 e F80 do capítulo 1 (aplicadas.json)."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[3] / "jubileus-01.md"
t = p.read_text(encoding="utf-8")
for a, b in [("E tu, escreve para ti toda a palavra", "E tu também, escreve para ti toda a palavra"),
             ("no dia dezesseis daquele mês", "no décimo sexto [dia] daquele mês"),
             ("relatou-lhe a divisão", "contou-lhe a divisão"),
             ("que eu te disser", "que eu te contar"),
             ("tudo o que eu lhes ordeno", "tudo o que eu lhes mando"),
             ("dia dezesseis.", "décimo sexto [dia] (F69)."),
             ("O eu de para que eu lhes dê testemunho foi mantido;", "O eu de para que [eu] lhes dê testemunho fica entre colchetes, porque o ge’ez não tem o pronome (F70);"),
             ("para que eu lhes dê testemunho", "para que [eu] lhes dê testemunho"),
             ("Ficou para que eu me encontre com eles", "Ficou para que me encontre com eles"),
             ("para que eu me encontre", "para que me encontre")]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8", newline="\n")
print("ok")

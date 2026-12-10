"""Registros da troca ordenança > ordenação (ሥርዓት), 10/12/2026."""
import pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; R = A.parents[5]
L = A.relative_to(R).as_posix()
def troca(t, a, b):
    assert t.count(a) == 1, a[:60]; return t.replace(a, b)
LIN = "- ሥርዓት / ሥርዐት: ordenação em todo o livro, como a entrada de 1:5, 1:10 e 1:14; as 7 unidades que tinham ordenança (32:11, 33:16, 33:19, 45:12, 48:8, 49:8, 49:22) passaram a ordenação, no texto, nos títulos e nas notas. Feito em 10/12/2026, com o sim de Walber; regra do glossário, sem decisão nova."
g = R / "GLOSSARIO.md"; t = g.read_text(encoding="utf-8")
t = troca(t, "\nResolvidos na triagem (" + L, "\n" + LIN + "\n\nResolvidos na triagem (" + L)
g.write_text(t, encoding="utf-8")
rp = R / "REVISAO-PENDENTE.md"; t = rp.read_text(encoding="utf-8")
t = troca(t, "| 45:12 | Quinta parte; quarta parte; ordenança |", "| 45:12 | Quinta parte; quarta parte; ordenação |")
rp.write_text(t, encoding="utf-8")
for c in (32, 33, 45, 48, 49):
    p = T / f"jubileus-{c:02d}-analise.md"; s = p.read_text(encoding="utf-8")
    p.write_text(s.rstrip("\n") + "\n\n### ordenação, 10/12/2026\n\n" + LIN + " Onde esta análise diz ordenança, vale ordenação.\n", encoding="utf-8")
d = R / "DIARIO.md"; t = d.read_text(encoding="utf-8")
t = t.rstrip("\n") + f"""

## 10/12/2026: Jubileus, ordenança passa a ordenação

- Sobra dos pontos dos lotes: ሥርዓት estava como ordenação em 28 lugares do texto e como ordenança em 7, e duas notas (45:12, 48:8) diziam seguir o glossário, que só tem ordenação. Walber disse sim à correção.
- Trocadas por script ({L}/ordenacao.py) as 7 unidades, no texto, nos títulos e nas notas: 32:11, 33:16, 33:19, 45:12, 48:8, 49:8, 49:22. Conferido que todas têm ሥርዓት ou ሥርዐት no ge’ez.
- Pendências sincronizadas, livro gerado de novo, verificar.py rodado. Os rascunhos e as conferências antigas ficam como estavam, como histórico.
"""
d.write_text(t + "\n", encoding="utf-8")
p = R / "PROGRESSO.md"; t = p.read_text(encoding="utf-8")
a = "Continua aberto estacte [?] (F28).\n"
t = troca(t, a, a + "- ሥርዓት: ordenança passou a ordenação nas 7 unidades que divergiam do glossário.\n")
p.write_text(t, encoding="utf-8")
print("ok")

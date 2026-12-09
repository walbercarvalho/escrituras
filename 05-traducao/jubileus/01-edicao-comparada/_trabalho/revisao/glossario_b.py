# Atualiza GLOSSARIO.md com a revisão B (F49): corrige três entradas antigas e
# acrescenta a seção da revisão. Cada troca tem de casar uma vez.
from pathlib import Path
g = Path(r"C:/Claude/Projetos/Escrituras/GLOSSARIO.md")
s = g.read_text(encoding="utf-8")
trocas = [
 ("- ተምዐ: indignar-se, forma derivada da família mʿʿ, p.325/PDF377; corrige a raiz tmʿ suposta na análise inicial.",
  "- ተምዐ: irar-se (revisto em 09/12/2026, F49; antes indignar-se), forma derivada da família mʿʿ, p.325/PDF377, como o nome መዓት, ira; corrige a raiz tmʿ suposta na análise inicial."),
 ("ትዝምድ: parentela, 25:5 (p.638/PDF690).", "ትዝምድ: linhagem, 25:5 (p.638/PDF690; revisto em 09/12/2026, F49, antes parentela)."),
 ("- ቀጽዐ: abater, 43:12 (Leslau qaṣʿa p.449/PDF501: humiliate, overthrow, crush).",
  "- ቀጽዐ: prostrar, 43:12 (Leslau qaṣʿa p.449/PDF501: humiliate, bend, make fall to the ground, overthrow, crush; revisto em 09/12/2026, F49, antes abater, que é de ጠብሐ)."),
]
for a, b in trocas:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s = s.rstrip("\n") + "\n\n" + Path(__file__).with_name("glossario-b.md").read_text(encoding="utf-8")
g.write_text(s, encoding="utf-8")
print("ok")

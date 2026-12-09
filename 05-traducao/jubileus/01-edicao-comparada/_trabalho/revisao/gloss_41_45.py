"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 41 a 45."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("- ተጋአዘ: contender, 43:2, com [?] (Leslau tagāʾaza p.174/PDF226: quarrel, dispute, contend); o sentido de repreender é do radical simples.",
  "- ተጋአዘ: disputar, 43:2, como 24:19 e 25:8 (Leslau tagāʾaza p.174/PDF226: quarrel, dispute, contend); o sentido de repreender é do radical simples. Antes contender[?]; fechado na revisão F49."),
 ("- አኪታ: serva, 44:19 e 44:27, com [?]: o Leslau não tem a forma; o aparato registra ልእክት nos manuscritos 12 20 21 35; o sentido vem do contexto. Palavra corrente para serva: አመት (p.26/PDF78).",
  "- ለአኪታ: criada, 44:19 e 44:27, como ለአኪት em 28:3: o ለ é da raiz, feminino de laʾāki, servant (Leslau p.303/PDF355), com o sufixo -ā que antecipa o nome; o aparato registra ልእክታ em 12 20 21 35. Serva é አመት (p.26/PDF78). Antes serva[?]; fechado na revisão F49."),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão do lote 41-45, 09/12/2026 (F49, frentes A e C)

Formas fixadas ou corrigidas na releitura dos capítulos 41 a 45 contra o impresso; páginas abertas em imagem nesta revisão.

- ተጋአዘ: disputar, também em 43:2 (era contender[?]). Fora do lote, 37:2 ainda tem contenderam.
- ለአኪት: criada, também em 44:19 e 44:27 (era serva[?]); o ለ é da raiz (L089).
- መበለ: dominar, também em 43:19 (domine) e 43:23 (domina); eram governar.
- እምቅድመ: por causa, também em 42:17 (por causa da fome; era diante da fome), como 45:8.
- በዲበ ፡ ምድር: sobre a terra, também em 45:14 (era na terra).
- -ሰ: porém, também em 41:14 e 41:15 (ዝየሰ, Não há aqui, porém; retificação F37 de ዝየስ), 43:4 (ዘንተሰ), 43:10 (አንሰ e አንትሙሰ), 45:3 (ይእዜሰ). ወ + palavra com -ሰ: e ..., porém, em 42:4, 42:5, 43:6, 43:15, 45:6 e 45:10 (eram mas ...).
- ባሕቱ: porém, também em 42:2 (E na terra do Gebts, porém, havia).
- -ኒ e -ሂ depois de nome: também, em 42:10 (ወዮሴፍኒ, ወስምዖንሂ), 43:5 (ወአሕስሊነሂ, ወአእዱጊነሂ), 43:11 (ወገብርከኒ, ወነፍሱኒ) e 44:33 (ወውሉድኒ).
- ከመ final: para que, também em 45:6 (para que habitassem); ከመ ... ወከመ: para que ... e para que, 45:16.
- ኀደገ com ከመ e subjuntivo: deixar que, 41:7 (não deixou que Selom casasse).
- እመ ... ወለእመ: se ... e se, também em 44:3 (era ou se).
- ወ jussivo depois de ordem: que, 41:26 (ordena aos filhos de Esrael que não haja).
- አቡሁ ፡ ለፈርዖን: pai do Faron, genitivo com sufixo, 43:19 (era pai para o Faron); o inglês dá a father to the pharaoh.
- ውስተ: em, também em 43:7 (examinava nos objetos deles).
- Objeto acrescentado sem sufixo no ge’ez: entre colchetes, 41:2 ([a] odiou), 41:23 ([o] achou), 41:24 (não [o] fez), 42:7 (não [o] souberam).

Pontos levantados e não decididos, para Walber: ወይእዜኒ fica E agora, sem também, em 45:3 e no livro todo; -ሂ e -ኒ depois de pronome em 43:5 (ንሕነሂ, ወንሕነሂ) e 44:10 (ወይእቲኒ); -ኬ enfático de 44:5 (አነኬ) sem forma fixada (então em 42:10, mas em 48:10); እመቦ ፡ ከመ talvez em 42:11 e se acaso em 14:22 e 44:3; እምቅድመ ፡ ገጸ ፡ ዐባር diante da face da fome em 40:4 e por causa da fome em 45:8; ኀደገ afastará em 41:26 (a ira e o flagelo); o -ሃ de nome próprio (ያዕቆብሃ 45:2, ፋሬስሃ, ሴሎምሃ) sem par no português; ለነ depois de አቡነ em 43:11 e 43:13 sem par; 43:9 com que nos defenderemos, com sem colchetes; numeral composto com ወ (41:1, 42:1, 44 e 45).
"""
g.write_text(t, encoding="utf-8")
print("ok")

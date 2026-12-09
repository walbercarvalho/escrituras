"""Acrescenta a cada análise de 46, 48, 49 e 50 um adendo com as leituras que a revisão F49 trocou (L091). O texto acima do adendo fica como histórico."""
import pathlib
T = pathlib.Path(__file__).resolve().parents[2]
CAB = "\n\n## Revisão F49, 09/12/2026: leituras que valem agora\n\nO texto acima é a análise feita antes da tradução e fica como histórico. Onde ele diverge, valem estas leituras ([relatório do lote 46-50](revisao/lote-46-50/RELATORIO.md)):\n\n"
AD = {
 46: ["46:3: ወዐሠርተ ፡ ወሰብዐተ, E dezessete: o primeiro ወ é conjunção e tem o seu e; o ወ interno do numeral segue a convenção do livro.",
      "46:5: በመዋዕል ፡ አመ, nos dias em que, como 28:9 e 49:19 (era no tempo em que).",
      "46:6: በዕለት, no dia[?], literal; durante o dia seria maʿālta (Leslau ʿəlat p.603/PDF655).",
      "46:13: ወእመ ፡ አኮሰ, e, se não, porém: o -ሰ é a partícula porém.",
      "46:14: ሊቃነ ፡ ገባር, chefes de trabalhadores, locução do Leslau (liqa gabbār p.178/PDF230); sem [?]."],
 48: ["48:9: ሥራያቲሆሙ, as feitiçarias deles: ሥራያት é plural de ሥራይ, feitiçaria; o feiticeiro é za-śərāy (Leslau p.536/PDF588). Não as pessoas.",
      "48:10: እከየሰኬ é እከየ, acusativo de እከይ, o mal (singular), com -ሰ e -ኬ (Leslau ʾəkay p.17/PDF69); o aparato separa os lemas.",
      "48:14: ምእተ ፡ እልፈ, cem miríades (Leslau ʾəlf p.19/PDF71: myriad); ይዳለጉ, ousados, de dalaga I, be bold (p.131/PDF183), como 37:6. Fica [?] em três e em por baixo."],
 49: ["49:15: ማኅፀት, ferir: o aparato tem ምሕፀት, nome verbal de maḥaṣa, smite, injure (Leslau p.337/PDF389).",
      "49:21: ወስቴቱ lido como ውስቴቱ, nela, como ወስተ de 16:30; a letra do impresso fica.",
      "49:23: ተዐድዉ, atravessaram[?], terceira pessoa do plural do perfeito (Leslau taʿadwa p.56/PDF108); a análise acima dava atravessastes."],
 50: ["50:11: ይሠጠው, que seja aceita: tasaṭwa, com ሰ no Leslau (p.519/PDF571); o manuscrito 20 tem ይሰጠው. Sem [?]."],
}
for c, itens in AD.items():
    p = T / f"jubileus-{c}-analise.md"
    t = p.read_text(encoding="utf-8")
    assert "## Revisão F49" not in t
    p.write_text(t.rstrip("\n") + CAB + "\n".join(f"- {i}" for i in itens) + "\n", encoding="utf-8")
print("ok")

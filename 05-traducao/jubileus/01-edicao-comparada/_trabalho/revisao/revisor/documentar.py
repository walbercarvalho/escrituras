"""Etapa 15: relatório, adendo das análises (L091), GLOSSARIO, REVISAO-PENDENTE, DIARIO, PROGRESSO e LICOES."""
import pathlib
A = pathlib.Path(__file__).resolve().parent
R = A.parents[5]
T = A.parents[1]
L = "05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisor"
PONTOS = """- 6:38 e 35:9: እምድኅረ ፡ ሞትከ, depois da tua morte; ሞትከ pode ser o nome com sufixo ou o verbo (depois que morreres); sem troca.
- 8:10: ዘአሐዱ ፡ ሱባዔ, cardinal, vertido primeira.
- 9:5: Arara (አራራ), única ocorrência da grafia, sem nome tradicional; a nota não a identifica com Ararat.
- 10:7: ኵሎ singular vertido todos (ኵሎሙ só em 21 63).
- 20:9: እክል com quatro palavras no livro (pão, mantimento, grão, alimento); ሰገደ ፡ ለ vertido diante de, como በቅድሜሁ no mesmo versículo.
- 22:28: a construção ዘበኵሉ ፡ ልብየ ፡ ወዘበምሕረትየ; os dois com ficaram entre colchetes, e a redação fica para revisão.
- 27:11: አምላከ ፡ ሰዳይ em construto (Amlak de Saday), e o glossário fixa Amlak Saday.
- 40:1: ነቅሀ, despertou (7:10, 40:1) e acordou (32:1, 32:26, 33:4).
- 42:13: ዓመተ ፡ ዐባር com forma de singular, vertido os anos.
- 48:9 e outros: Faron sem artigo até o capítulo 41 e o Faron de 43 em diante."""
(A / "RELATORIO.md").write_text(f"""# Revisor independente de Jubileus (etapa 15 da revisão F49), 10/12/2026

## Método

- Amostra: uma unidade por capítulo, sorteada por sortear.py (semente 20261210): 50 unidades. amostra.json, amostra-1.md (1-25), amostra-2.md (26-50).
- Dois revisores Fable 5.2, sem a conversa da revisão, só com INSTRUCOES.md (AGENTS.md, F13, F51, F56, F57). Cada um gravou propostas com página e linha (propostas-R1, propostas-R2).
- A sessão julgou cada proposta contra o ge’ez (L088). Conferiu no impresso as duas de confiança alta: CSCO510 p.243/PDF260, aparato de 48:9 (ያውድቀከ no ms. 25; ያውድቅ em 47 58), e p.150/PDF167, aparato de 27:11 (ያልህቅ e ይባርክ no ms. 9). As demais páginas citadas foram abertas pelos revisores.
- aplicar.py grava as aceitas, com um ajuste (22:28), e as da sessão (propostas-S.json) que estendem o mesmo achado fora da amostra; registro em aplicadas.json. md01.py leva a troca de 1:5 ao Markdown do capítulo 1, que não sai do gerador.

## Resultado

- Propostas: 39 (R1: 15, das quais 8 com troca; R2: 24, das quais 20 com troca).
- Aceitas: 28 dos revisores, uma com ajuste; nenhuma recusada. Mais 10 da sessão. Total: 38 trocas (24 no português, 10 nas notas, 4 em títulos).
- Amostra: o texto mudou em 14 das 50 unidades (2:20, 3:31, 7:27, 15:11, 17:18, 21:18, 22:28, 27:11, 28:13, 36:14, 41:12, 43:20, 47:8, 48:9); 16 tiveram alguma troca. Fora da amostra: 1:5, 15:4, 15:9, 28:11, 28:14, 28:15, 28:18, 28:22 e 49:1.
- Marcas [?]: sem mudança, 185. verificar.py: 1308 registros, 0 falhas.

## Principais achados

- Sufixo -ከ assimilado ao ቅ final: ያልህቀ (27:11) e ያውድቀ (48:9) têm o sufixo; o te sai dos colchetes. A varredura dos [te] do livro não achou outro caso.
- ወጸውዐ masculino em 28:11-22: e ele chamou (era e chamou, que lia Leya como sujeito).
- ማእከሌየ ፡ ወማእከሌ-: entre mim e entre ti/vós em 1:5, 15:4, 15:9, 15:11.
- Coerência: ክብር honra também em 43:20 (era glória); ዐስብ salário em 47:8 (era paga, palavra de ደነስ).
- ወ depois de negação, nem: 17:18 e 21:18. ሞትኩ verbo: depois que eu morrer (7:27). ላዕለ ፡ ኵሎሙ: sobre todos (3:31). eu sem አነ retirado em 2:20. ሎቱ: concebeu para ele (41:12). nada a mais em 36:14.
- Notas e títulos: 35:9 (três formas), 49:12 e 49:1 (abater), 15:11 (voz de ተከሰቡ e ሮስ).

## Pontos para Walber, sem troca

{PONTOS}

## Leitura do resultado

Quase um terço das unidades sorteadas ainda tinha algo a trocar no texto depois das frentes A, B e C. Os achados são de três tipos: forma (sufixo, gênero do verbo, preposição repetida), coerência de termo entre capítulos distantes e nota que não acompanhou o texto. Nenhum muda o sentido do livro; vários mudam a fidelidade da palavra.

## Falta

Balanço do livro (etapa 16).
""", encoding="utf-8")

AD = {
 2: ["2:20: sem አነ no ge’ez, o eu sai (e a registrei; E lhes farei conhecer)."],
 3: ["3:31: ላዕለ ፡ ኵሎሙ, sobre todos."],
 7: ["7:27: እምድኅረ ፡ ሞትኩ, depois que eu morrer: ሞትኩ é verbo."],
 15: ["15:4, 15:9, 15:11: ማእከሌየ ፡ ወማእከሌ-, entre mim e entre ti/vós.", "15:11: ተከሰቡ, passivo-reflexivo; ሮስ, macho, primeira ocorrência."],
 17: ["17:18: ወኢጐንደየ depois de negação, nem tardou."],
 21: ["21:18: ወኢትብላዕ, nem comas."],
 22: ["22:28: os dois com do português ficam entre colchetes; a construção ዘበኵሉ ፡ ልብየ fica para revisão."],
 27: ["27:11: ያልህቀ tem o sufixo -ከ assimilado ao ቅ; te faça crescer, sem colchetes."],
 28: ["28:11-22: ወጸውዐ masculino, e ele chamou."],
 36: ["36:14: ወአልብየ ፡ ዘእብል, não tenho o que dizer."],
 41: ["41:12: ወፀንሰት ፡ ሎቱ, concebeu para ele."],
 43: ["43:20: ክብር, honra."],
 47: ["47:8: ዐስብ, salário."],
 48: ["48:9: ያውድቀ tem o sufixo -ከ assimilado ao ቅ (ያውድቀከ no ms. 25); fazer-te cair, sem colchetes."],
}
CAB = f"\n\n### Revisor independente (etapa 15), 10/12/2026\n\nValem também estas leituras ([relatório]({L.split('_trabalho/')[1]}/RELATORIO.md)):\n\n"
for c, itens in AD.items():
    p = T / f"jubileus-{c:02d}-analise.md"
    if not p.exists():
        continue
    t = p.read_text(encoding="utf-8")
    assert "Revisor independente (etapa 15)" not in t
    p.write_text(t.rstrip("\n") + CAB + "\n".join(f"- {i}" for i in itens) + "\n", encoding="utf-8")

g = R / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
a = "- ሮስ: macho, 47:2 (Leslau ros p.477/PDF529: male, child); a palavra corrente é ተባዕት (p.569/PDF621)."
assert t.count(a) == 1
t = t.replace(a, "- ሮስ: macho, 15:11, 15:12, 15:14 e 47:2 (Leslau ros p.477/PDF529: male, child); a palavra corrente é ተባዕት (p.569/PDF621). A primeira ocorrência é 15:11 (achado do revisor independente).")
t = t.rstrip("\n") + f"""

## Jubileus: revisor independente, 10/12/2026 (etapa 15 da revisão F49)

Dois revisores sem a conversa da revisão leram uma amostra de 50 unidades (uma por capítulo). Relatório: {L}/RELATORIO.md.

- ክብር: honra também em 43:20 (era glória), como as demais ocorrências do livro.
- ዐስብ: salário também em 47:8 (era paga); paga fica para ደነስ.
- ማእከለ repetida: entre mim e entre ti/vós (1:5, 15:4, 15:9, 15:11).
- Sufixo -ከ depois de ቅ final, escrito numa letra só: ያልህቀ (27:11), ያውድቀ (48:9); o pronome sai dos colchetes.
- Pronome sujeito: entra sem colchetes quando o português precisa dele para dizer o gênero que o verbo ge’ez marca (28:11-22, e ele chamou); sai quando só repete a pessoa do verbo (2:20, eu).

Pontos levantados e não decididos, para Walber: ነቅሀ despertou e acordou; እክል com quatro palavras; ሰገደ ፡ ለ; አምላከ ፡ ሰዳይ em construto; Faron com e sem artigo; 6:38 e 35:9 ሞትከ; 9:5 Arara; 8:10, 10:7, 22:28, 42:13 (ver o relatório).
"""
g.write_text(t, encoding="utf-8")

rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
assert "Jubileus: revisor independente" not in t
t = t.rstrip("\n") + f"""

## Jubileus: revisor independente, 10/12/2026 (etapa 15)

Amostra de 50 unidades, uma por capítulo, lida por dois revisores sem a conversa da revisão. 38 trocas aplicadas; nenhuma marca [?] entrou ou saiu (185). Relatório: [revisor independente]({L}/RELATORIO.md).

Achados sem troca, para revisão futura:

{PONTOS}
"""
rp.write_text(t, encoding="utf-8")

d = R / "DIARIO.md"
t = d.read_text(encoding="utf-8")
assert "revisor independente de Jubileus" not in t
t = t.rstrip("\n") + f"""

## 10/12/2026: revisor independente de Jubileus (etapa 15)

- Amostra sorteada por script (semente 20261210): uma unidade por capítulo, 50 no total. Dois revisores Fable 5.2, sem a conversa da revisão, com INSTRUCOES.md.
- 39 propostas; 28 aceitas (uma com ajuste, 22:28), nenhuma recusada; 10 da sessão estendem os mesmos achados fora da amostra. 38 trocas: 24 no português, 10 nas notas, 4 em títulos.
- Na amostra, o texto mudou em 14 de 50 unidades. Fora dela: 1:5, 15:4, 15:9, 28:11-22, 49:1.
- Conferidos no impresso pela sessão: aparatos de 48:9 (CSCO510 p.243/PDF260) e 27:11 (p.150/PDF167), que mostram o sufixo -ከ assimilado ao ቅ.
- pendências sincronizadas nos 50 capítulos (as da frente D não tinham sido); jubileus-01.md acertado à mão (md01.py), porque o gerador não escreve o capítulo 1. verificar.py: 1308 registros, 0 falhas; 185 [?].
- Relatório: [revisor independente]({L}/RELATORIO.md). Lição nova: L098.
- Próximo: balanço do livro (etapa 16).
"""
d.write_text(t, encoding="utf-8")

p = R / "PROGRESSO.md"
t = p.read_text(encoding="utf-8")
i = t.index("- Frente D (nomes e Tosaka)"); j = t.index("\n", i) + 1
t = t[:j] + f"- Revisor independente (amostra de 50 unidades): feito. 38 trocas; o texto mudou em 14 das 50 unidades sorteadas; [?] sem mudança (185). [Relatório]({L}/RELATORIO.md). Falta o balanço.\n" + t[j:]
p.write_text(t, encoding="utf-8")

li = R / "LICOES.md"
t = li.read_text(encoding="utf-8")
assert "### L098" not in t
t = t.rstrip("\n") + f"""

### L098: Revisor sem a conversa acha o que três frentes deixaram passar

Data: 10/12/2026. Depois das frentes A, B, C e D de Jubileus, dois revisores sem a conversa leram 50 unidades sorteadas e acharam algo a trocar no texto em 14. Os tipos: sufixo escrito numa letra só (ያልህቀ, ያውድቀ), gênero do verbo que o português apagou (ወጸውዐ, e ele chamou), preposição repetida (ማእከሌየ ፡ ወማእከሌከ), termo que variou longe do resto (ክብር, ዐስብ) e nota que não acompanhou o texto. Uso: em cada livro, fechar com uma amostra sorteada lida por outro modelo, e estender cada achado ao livro inteiro por busca antes de aplicar. Também: o Markdown do capítulo 1 de Jubileus não sai do gerador e precisa de acerto à mão. Limite: amostra de uma unidade por capítulo; a taxa estimada vale para este livro. Evidência: [relatório]({L}/RELATORIO.md).
"""
li.write_text(t + "\n", encoding="utf-8")
print("ok")

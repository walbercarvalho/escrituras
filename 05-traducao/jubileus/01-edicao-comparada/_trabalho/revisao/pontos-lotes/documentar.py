"""Registros das decisões F67 a F82 (pontos dos lotes de Jubileus): glossário, revisão pendente, análises, balanço, diário e progresso."""
import json, pathlib, collections
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; J = A.parents[2]; R = A.parents[5]
L = A.relative_to(R).as_posix()
def troca(t, a, b):
    assert t.count(a) == 1, a[:60]; return t.replace(a, b)
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
n = collections.Counter(a["decisao"] for a in ap if a["campo"] != "nota")
DEC = f"""- -ኒ e -ሂ depois de pronome pessoal: também, sempre (F67); ወይእዜኒ continua E agora, locução fixa; ወዘሂ, quem, não entra. Mudaram 1:7, 6:5, 6:32, 21:5, 22:10, 22:16, 22:19, 23:32, 24:3, 25:8, 30:11, 33:13, 35:15, 35:17, 43:5 e 44:10.
- -ኬ enfático: pois (F68); mudaram 7:35, 42:10 e 44:5 (26:6 já tinha pois; 48:10 pela L095).
- Números de 11 a 19: forma portuguesa; cardinal treze, dezessete; ordinal décimo terceiro, décimo sétimo, com [dia] quando o ge’ez não tem a palavra (F69). O e do ge’ez fica dentro da palavra portuguesa: exceção à F51, e falso positivo de contar_e.py. Mudaram 1:1, 3:17, 5:23, 5:26, 5:31, 6:29, 10:16, 10:21, 11:18, 17:15, 32:2, 32:4 e 32:33.
- Pronome sujeito sem par no ge’ez: sai quando a frase fica clara; [ele] entre colchetes quando sem ele não se sabe quem age (F70); {n['F70']} trocas na varredura do livro (registro pron-propostas.json).
- Número gramatical: o do ge’ez, nos verbos e nos nomes, com concordância pelo sentido quando o sujeito é coletivo (F71). Mudaram 6:11, 8:12, 10:9, 19:22, 31:17, 31:18, 32:26, 42:13, 46:1, 46:13, 48:14 e 49:16; ኵሉ sem nome (10:7, todos) fica pelo referente.
- Perfeito em frase de lei: futuro do subjuntivo, com nota (F72); notas novas em 50:8 e 50:12.
- ካልእ com possessivo: companheiro (F73); 4:5 deixou próximo. As recíprocas ficam um... o outro.
- ክረምት: invernos, sempre (F74); 40:11 e 40:12 deixaram anos.
- አዕሩግ: velhos (23:16); ሊቃናት: anciãos (23:19) (F75). Leslau ʾaraga p.37/PDF89; liq p.317/PDF369.
- እመቦ ፡ ከመ: se acaso (F76); 42:11 deixou talvez, duas vezes.
- ኀደገ em 3:7: deixa, exceção confirmada (F77).
- ኀደገ em 41:26: e [ele] remitirá a ira e o flagelo (F78); remitir vale para falta e para pena.
- አዘዘ: mandar; ሠርዐ: ordenar, ou estabelecer onde já estava (F79). {n['F79']} trocas em 50 unidades; as formas de ሠርዐ (34 unidades) ficaram ordenar. Dar ordens (22:25, 36:17) e as ordens (25:7) ficaram como perífrase.
- ነገረ: contar, sempre; o nome ነገር fica palavra, coisa ou relato, pelo sentido (F80). Mudaram 1:4, 1:5, 4:18, 4:24, 26:3, 30:21, 31:1, 31:15, 35:5, 35:6, 36:3, 39:18, 40:12, 41:16 e 49:22.
- ወእመሂ / ወእመኒ disjuntivo: ou, seja... seja, sem e; exceção à F51, com nota (F81).
- አሐዱ nas datas: um (no ano um, a semana um); ቀዳሚ: primeiro (F82). Mudaram 4:27, 8:10, 13:8, 19:1 e 32:33."""
TRI = """- Sem troca, conferidos: ኢይክል (10:8) e os negados de 25:4-10 são primeira pessoa (ኢ + እ- escreve-se ኢይ-); አልህቀከ em 15:4, 15:20 e 32:18 tem ህ no impresso, a mesma letra de ላህመ e ላህም nas mesmas páginas (CSCO510 p.87/PDF104, p.89/PDF106, p.178/PDF195, ampliação 14x a 16x); ይሠረዉ (31:17, 37:23) é passivo com o t assimilado, como ይጼዐን em 50:12; እንተ em 8:12 é preposição (pelo meio); ቅሩብ ፡ ውስተ (9:4); o -ሃ de nome próprio (45:2); ላዕሌሆሙ (46:15); ተቀንዩ (48:18), serviram, como o glossário.
- Já resolvidos antes: ኰነነ (revisão de 6-15); profanar em 50 (nenhuma ocorrência); 47-50 sem frente A (F55); 48:10 (L095).
- Por regra fechada (AGENTS, passo 5, e glossário): ይኩን jussivo, seja (26:28, 26:33); subjuntivos de 37:12; [com] em 43:9; ለነ, de nós, em 43:11 e 43:13; Amlak por Deus em 44:5 e 45:3; por causa da fome em 40:4, como 42:17 e 45:8.
- Continua aberto: estacte [?] (3:27, 16:24, 42:20), pela F28."""
g = R / "GLOSSARIO.md"; t = g.read_text(encoding="utf-8")
assert t.count("Pontos levantados e não decididos, para Walber:") == 8
t = t.replace("Pontos levantados e não decididos, para Walber:", "Pontos levantados, decididos por Walber ou resolvidos na triagem em 10/12/2026 (F67 a F82; ver a seção final):")
t = troca(t, "porque não há desamparo nem censura. Aguarda confirmação de Walber.", "porque não há desamparo nem censura. Confirmado por Walber em 10/12/2026 (F77).")
t = troca(t, "continuam abertos 8:10, 10:7 e 42:13 (ver o relatório).", "8:10, 10:7 e 42:13 resolvidos em 10/12/2026 (F82, F71; seção final).")
t = t.rstrip("\n") + f"\n\n## Jubileus: pontos dos lotes decididos por Walber, 10/12/2026 (F67 a F82)\n\n{DEC}\n\nResolvidos na triagem ({L}/triagem.md):\n\n{TRI}\n\nRegistro das trocas: {L}/aplicadas.json.\n"
g.write_text(t, encoding="utf-8")
rp = R / "REVISAO-PENDENTE.md"; t = rp.read_text(encoding="utf-8")
t = troca(t, "Continuam abertos 8:10, 10:7 e 42:13.", "8:10, 10:7 e 42:13 resolvidos em 10/12/2026 (F82, F71; seção seguinte).")
t = t.rstrip("\n") + f"\n\n### Jubileus: pontos dos lotes decididos em 10/12/2026 (F67 a F82)\n\nOs pontos que cada lote deixou para Walber no GLOSSARIO.md foram decididos (quinze perguntas e uma extra) ou resolvidos na triagem. Continua aberto estacte [?], pela F28.\n\n{DEC}\n\n{TRI}\n"
rp.write_text(t, encoding="utf-8")
por = {}
for a in ap:
    c = int(a["unidade"].split(":")[0]) if a["unidade"][0].isdigit() else 1
    por.setdefault(c, set()).add(a["decisao"])
for c, ds in sorted(por.items()):
    p = T / f"jubileus-{c:02d}-analise.md"
    if not p.exists(): continue
    s = p.read_text(encoding="utf-8"); assert "F67 a F82" not in s
    itens = [l for l in DEC.splitlines() if any(f"({d})" in l for d in ds)]
    if "B" in ds or "glossário" in ds: itens.append(TRI.splitlines()[2])
    p.write_text(s.rstrip("\n") + "\n\n### Decisões de Walber F67 a F82, 10/12/2026 (pontos dos lotes)\n\nValem também estas leituras:\n\n" + "\n".join(itens) + "\n", encoding="utf-8")
tot = sum(1 for a in ap if a["campo"] != "nota")
b = J / "balanco.md"; t = b.read_text(encoding="utf-8")
t = troca(t, "Continuam abertos 8:10, 10:7 e 42:13. Cada relatório de lote tem a sua lista de po",
          f"As sobras 8:10, 10:7 e 42:13 e os pontos que cada lote deixou para Walber foram decididos em 10/12/2026 (F67 a F82): {tot} trocas no texto e nos títulos, mais notas ([registro](" + L.split("01-edicao-comparada/")[1] + "/aplicadas.json), [triagem](" + L.split("01-edicao-comparada/")[1] + "/triagem.md)). Continua aberto estacte [?] (F28). Cada relatório de lote tem a sua lista de po")
b.write_text(t, encoding="utf-8")
cont = ", ".join(f"{k} {v}" for k, v in sorted(n.items()))
d = R / "DIARIO.md"; t = d.read_text(encoding="utf-8")
t = t.rstrip("\n") + f"""

## 10/12/2026: Jubileus, pontos dos lotes decididos (F67 a F82)

- Reunidos os pontos "não decididos, para Walber" das oito seções de lote do GLOSSARIO.md e as três sobras do revisor (8:10, 10:7, 42:13); triagem em {L}/triagem.md.
- Resolvidos sem pergunta: 13 pontos conferidos ou já resolvidos e 6 cobertos por regra fechada (lista na triagem). Conferência no impresso de አልህቀከ (15:4, 15:20, 32:18): CSCO510 p.87/PDF104, p.89/PDF106, p.178/PDF195, ampliação 14x a 16x; forma recebida confirmada.
- Walber respondeu a quinze perguntas e a uma extra (F67 a F82), uma de cada vez, todas pela recomendação. Abertos para as perguntas: Leslau ʾaraga p.37/PDF89, ləhqa p.309/PDF361 e liq p.317/PDF369.
- As perguntas 1 a 13 anunciavam 14 pontos; o ponto de እምቅድመ ፡ ገጸ já estava fixado no glossário e o de ordenar/contar foi dividido em dois, e o total ficou 15. Corrigido nos registros F67 a F79.
- Trocas por script ({L}/aplicar.py, aplicar82.py, aplicar_pron.py e ajustar_notas.py): {tot} no texto e nos títulos ({cont}), mais notas. A varredura de pronomes (F70) foi proposta por um subagente, com o ge’ez de cada unidade, e conferida antes de aplicar.
- Ficaram fora: ordenança (7 vezes) contra ordenação do glossário para ሥርዓት, cujas notas dizem seguir o glossário; dar ordens (22:25, 36:17) e as ordens (25:7), perífrases do verbo አዘዘ. Ver as pendências.
- Livro gerado de novo; verificar.py e contar_e.py rodados antes do commit.
"""
d.write_text(t + "\n", encoding="utf-8")
p = R / "PROGRESSO.md"; t = p.read_text(encoding="utf-8")
a = "- Oito pontos do revisor decididos por Walber (F59 a F66): 47 trocas. Continuam abertos 8:10, 10:7 e 42:13.\n"
t = troca(t, a, "- Oito pontos do revisor decididos por Walber (F59 a F66): 47 trocas.\n" + f"- Pontos dos lotes e sobras do revisor decididos por Walber (F67 a F82): {tot} trocas. Continua aberto estacte [?] (F28).\n")
p.write_text(t, encoding="utf-8")
li = R / "LICOES.md"; t = li.read_text(encoding="utf-8"); assert "### L099" not in t
t = t.rstrip("\n") + f"""

### L099: Pontos de lote acumulados pedem triagem antes das perguntas, e varredura de pronome precisa de conferência

Data: 10/12/2026. Os pontos "para Walber" de oito lotes de Jubileus somavam mais de quarenta itens; a triagem resolveu 19 sem pergunta (conferência no original ou regra já fechada) e reduziu as perguntas a 15 e uma extra. A varredura da F70 foi proposta por um subagente com o ge’ez de cada unidade e o trecho antigo único: 239 propostas, todas casaram, porque o subagente reconferiu os dados que mudaram durante o trabalho. Na conferência mudaram 5 propostas e entraram 5 colchetes: o subjuntivo de primeira pessoa é igual ao de terceira em português (para que [eu] seja, depois que [eu] morrer), e ወጸውዐ masculino pede [ele] chamou depois de ela deu à luz em todas as ocorrências, não só nas propostas. Uso: triar antes de perguntar; contar os pontos antes de anunciar o número; varredura de pronome com trecho antigo único, conferência das leituras ambíguas e extensão do padrão às unidades sem proposta. Limite: os critérios de pronome valem para prosa narrativa com diálogo. Evidência: [triagem]({L}/triagem.md), [registro]({L}/aplicadas.json).
"""
li.write_text(t, encoding="utf-8")
print("ok", tot, cont)

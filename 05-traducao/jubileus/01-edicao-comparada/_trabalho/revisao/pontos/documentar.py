"""Registros das decisões F59 a F66: glossário, revisão pendente, análises, balanço, diário e progresso."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; J = A.parents[2]; R = A.parents[5]
L = A.relative_to(R).as_posix()
def troca(t, a, b):
    assert t.count(a) == 1, a[:60]; return t.replace(a, b)
DEC = """- ነቅሀ: despertou nas 7 ocorrências (F59); mudaram 32:1, 32:26 e 33:4 (era acordou). Leslau naqha p.399/PDF451: wake up.
- እክል: mantimento nas 7 ocorrências (F60); mudaram 11:22 e 15:2 (grão), 20:9 (pão) e 31:16 (alimento).
- ሰገደ: com ለ, prostrar-se a; com ቅድመ, diante de (F61). Mudaram 19:6, 20:8, 20:9, 26:23, 26:24, 31:22, 33:23, 36:5 e 43:8.
- አምላከ ፡ ሰዳይ: fica Amlak Saday, com a forma de construção explicada nas notas de 15:3 e 27:11 (F62).
- Faron: sem artigo em todo o livro (F63); mudaram as ocorrências dos capítulos 43 a 49.
- እምድኅረ ፡ ሞትከ: fica depois da tua morte, com a leitura verbal na nota de 6:38 e 35:9 (F64).
- አራራ: fica Arara em 9:5, com os mss. 21 e 63 (Ararat) na nota, sem identificação (F65).
- 22:28: o que [está] em todo o meu coração e o que [está] na minha misericórdia; sai o [com] que o ge’ez não tem (F66)."""
g = R / "GLOSSARIO.md"; t = g.read_text(encoding="utf-8")
t = troca(t, "Pontos levantados e não decididos, para Walber: ነቅሀ despertou e acordou; እክል com quatro palavras; ሰገደ ፡ ለ; አምላከ ፡ ሰዳይ em construto; Faron com e sem artigo; 6:38 e 35:9 ሞትከ; 9:5 Arara; 8:10, 10:7, 22:28, 42:13 (ver o relatório).",
          "Pontos levantados: oito decididos por Walber em 10/12/2026 (F59 a F66, seção seguinte); continuam abertos 8:10, 10:7 e 42:13 (ver o relatório).")
t = troca(t, "filha do Faron; o latim tem termot", "filha de Faron; o latim tem termot")
t = troca(t, "- አቡሁ ፡ ለፈርዖን: pai do Faron, genitivo com sufixo", "- አቡሁ ፡ ለፈርዖን: pai de Faron, genitivo com sufixo")
t = t.rstrip("\n") + f"\n\n## Jubileus: oito pontos do revisor decididos por Walber, 10/12/2026 (F59 a F66)\n\n{DEC}\n\nRegistro das trocas: {L}/aplicadas.json.\n"
g.write_text(t, encoding="utf-8")
rp = R / "REVISAO-PENDENTE.md"; t = rp.read_text(encoding="utf-8")
t = t.rstrip("\n") + f"\n\n### Jubileus: decididos em 10/12/2026 (F59 a F66)\n\nDos achados sem troca acima, Walber decidiu oito: ሞትከ (6:38, 35:9), Arara (9:5), እክል e ሰገደ ፡ ለ (20:9 e livro inteiro), 22:28, Amlak Saday (27:11), ነቅሀ (40:1 e livro inteiro) e Faron. Continuam abertos 8:10, 10:7 e 42:13.\n\n{DEC}\n"
rp.write_text(t, encoding="utf-8")
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
por = {}
for a in ap:
    c = int(a["unidade"].split(":")[0]); por.setdefault(c, set()).add(a["decisao"])
for c, ds in sorted(por.items()):
    p = T / f"jubileus-{c:02d}-analise.md"
    if p.exists():
        s = p.read_text(encoding="utf-8"); assert "F59 a F66" not in s
        itens = [l for l in DEC.splitlines() if any(f"({d})" in l or f"{d})" in l for d in ds)]
        p.write_text(s.rstrip("\n") + "\n\n### Decisões de Walber F59 a F66, 10/12/2026\n\nValem também estas leituras:\n\n" + "\n".join(itens) + "\n", encoding="utf-8")
b = J / "balanco.md"; t = b.read_text(encoding="utf-8")
i = t.index("Pontos sem troca, levantados na revisão e guardados para Walber"); j = t.index("Cada relatório de lote tem a sua lista de pontos para Walber.", i)
t = t[:i] + "Pontos do revisor independente decididos por Walber em 10/12/2026 (F59 a F66): despertou para ነቅሀ, mantimento para እክል, prostrar-se a para ሰገደ ፡ ለ, Amlak Saday com nota, Faron sem artigo, depois da tua morte com nota, Arara com nota e a redação de 22:28; 47 trocas ([registro](" + L.split("01-edicao-comparada/")[1] + "/aplicadas.json)). Continuam abertos 8:10, 10:7 e 42:13. " + t[j:]
b.write_text(t, encoding="utf-8")
d = R / "DIARIO.md"; t = d.read_text(encoding="utf-8")
t = t.rstrip("\n") + f"""

## 10/12/2026: Jubileus, oito pontos do revisor decididos (F59 a F66)

- Walber respondeu às oito perguntas, uma de cada vez, todas pela recomendação. Antes de perguntar foram abertos Leslau naqha p.399/PDF451, o aparato de 9:5 (CSCO510 p.58/PDF75) e CSCO511 p.57/PDF94 e p.134/PDF171.
- Aplicadas 47 trocas por script ({L}/aplicar.py): F59 3, F60 7, F61 10, F62 2 notas, F63 20, F64 2 notas, F65 1 nota, F66 2.
- Duas falhas do agente nas perguntas, corrigidas no registro: እክል tem 7 ocorrências, não 8; a pergunta 6 grafou ጅ por ኅ.
- GLOSSARIO, REVISAO-PENDENTE, análises e balanço atualizados; livro gerado de novo; verificação a seguir no commit.
- Continuam abertos do revisor 8:10, 10:7 e 42:13, e os pontos para Walber de cada lote no GLOSSARIO.md.
"""
d.write_text(t + "\n", encoding="utf-8")
p = R / "PROGRESSO.md"; t = p.read_text(encoding="utf-8")
a = "Revisão F49 concluída; aprovação integral de Walber pendente.\n"
t = troca(t, a, a + "- Oito pontos do revisor decididos por Walber (F59 a F66): 47 trocas. Continuam abertos 8:10, 10:7 e 42:13.\n")
p.write_text(t, encoding="utf-8")
print("ok")

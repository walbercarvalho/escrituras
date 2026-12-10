"""Aplica as decisões F67 a F81 (pontos dos lotes de Jubileus), menos a F70 (pronomes, em aplicar_pron.py),
e as correções cobertas por regra fechada (triagem.md, grupo B). Grava aplicadas.json."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
docs, ap = {}, []
def reg(u):
    c = int(u.split(":")[0]) if u[0].isdigit() else 1
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b, dec):
    r = reg(u); assert r[campo].count(a) == 1, (u, campo, a, r[campo].count(a))
    r[campo] = r[campo].replace(a, b); ap.append({"decisao": dec, "unidade": u, "campo": campo, "antigo": a, "novo": b})
def pt(u, a, b, dec): tr(u, "portugues", a, b, dec)
def nota(u, txt, dec):
    r = reg(u); assert txt not in r["nota"]
    r["nota"] = r["nota"].rstrip() + " " + txt
    ap.append({"decisao": dec, "unidade": u, "campo": "nota", "antigo": "", "novo": txt})

# F67: -ኒ / -ሂ depois de pronome = também
for u, a, b in [("1:7", "E tu, escreve", "E tu também, escreve"), ("6:5", "E vós, crescei", "E vós também, crescei"),
                ("6:32", "E tu, ordena", "E tu também, ordena"), ("21:5", "E tu, meu filho", "E tu também, meu filho"),
                ("22:10", "E tu, meu filho Yaaqob", "E tu também, meu filho Yaaqob"), ("22:16", "E tu, meu filho Yaaqob", "E tu também, meu filho Yaaqob"),
                ("22:19", "E tu, meu filho Yaaqob", "E tu também, meu filho Yaaqob"), ("23:32", "E tu, Muse", "E tu também, Muse"),
                ("24:3", "e eu te darei pão", "e eu também te darei pão"), ("25:8", "E eu não quero", "E eu também não quero"),
                ("30:11", "E tu, Muse", "E tu também, Muse"), ("33:13", "E tu, Muse", "E tu também, Muse"),
                ("35:15", "E tu me dizes", "E tu também me dizes"), ("35:17", "E tu não temas", "E tu também não temas"),
                ("43:5", "Eis: nós e os nossos sacos também", "Eis: nós também e os nossos sacos também"),
                ("43:5", "e nós e os nossos jumentos também", "e nós também e os nossos jumentos também"),
                ("44:10", "E ela [era] a boa", "E ela também [era] a boa")]:
    pt(u, a, b, "F67")

# F68: -ኬ = pois
pt("7:35", "e também toda árvore que dá fruto", "e toda árvore, pois, que dá fruto", "F68")
pt("42:10", "Então me deixastes sem filhos!", "Pois me deixastes sem filhos!", "F68")
pt("42:10", "Sobre mim, então, veio", "Sobre mim, pois, veio", "F68")
tr("42:10", "nota_titulo", "então", "pois", "F68")
pt("44:5", "Eu sou o Deus dos teus pais, Deus de Abreham", "Eu, pois, [sou] o Amlak dos teus pais, Amlak de Abreham", "F68")
nota("44:5", "አነኬ: Eu, pois; -ኬ enfático vertido por pois (F68). አምላከ: Amlak, como o glossário; o português tinha Deus. [sou] acrescentado: o ge’ez não tem verbo.", "F68")
pt("45:3", "Egziabher, Deus de Esrael, e Deus de Abreham, e Deus de Yeshaq", "Egziabher, Amlak de Esrael, e Amlak de Abreham, e Amlak de Yeshaq", "glossário")
nota("45:3", "አምላከ: Amlak, como o glossário; o português tinha Deus.", "glossário")
nota("7:35", "ወኵሎኬ: e toda, pois; -ኬ enfático vertido por pois (F68); o português tinha também.", "F68")
nota("42:10", "-ኬ de አምከንክሙኒኬ e de ላዕሌየኬ: pois, como no resto do livro (F68); o português tinha então.", "F68")

# F69: números de 11 a 19 na forma portuguesa
for u, a, b in [("1:1", "no dia dezesseis daquele mês", "no décimo sexto [dia] daquele mês"), ("3:17", "no dia dez e sete,", "no décimo sétimo [dia],"),
                ("5:23", "até o dia dez e seis", "até o décimo sexto [dia]"), ("5:23", "no dez e sete, à tarde", "no décimo sétimo [dia], à tarde"),
                ("5:26", "dez e cinco côvados", "quinze côvados"), ("5:31", "E no dia dez e sete do segundo mês", "E no décimo sétimo dia do segundo mês"),
                ("6:29", "Dez e três sábados", "Treze sábados"), ("10:16", "dez e nove jubileus", "dezenove jubileus"),
                ("10:21", "três e dez nele", "treze nele"), ("10:21", "e dez e três estádios", "e treze estádios"),
                ("11:18", "filho de dez e quatro anos", "filho de catorze anos"), ("17:15", "no dia doze deste mês", "no décimo segundo [dia] deste mês"),
                ("32:2", "no dia catorze deste mês", "no décimo quarto [dia] deste mês"), ("32:4", "E no dia quinze deste mês", "E no décimo quinto [dia] deste mês"),
                ("32:33", "no dia onze do oitavo mês", "no décimo primeiro [dia] do oitavo mês")]:
    pt(u, a, b, "F69")

# F71: número do ge'ez
pt("8:12", "este rio sai e derrama as suas águas", "este rio sai e derramam as suas águas", "F71")
nota("8:12", "ወይክዑ ፡ ማያቲሁ: e derramam as suas águas; o verbo está no plural, e o sujeito pode ser impessoal ou as próprias águas (F71).", "F71")
pt("10:9", "Que fique diante dele a décima parte deles", "Que fiquem diante dele a décima parte deles", "F71")
nota("10:9", "ይትረፉ: que fiquem, plural no ge’ez com ዐሥራቶሙ, a décima parte deles; concordância pelo sentido (F71).", "F71")
pt("19:22", "assim também será contada a sua descendência", "assim também serão contados a sua descendência", "F71")
nota("19:22", "ይትኌለቁ: serão contados, plural no ge’ez com o coletivo ዘርኡ, a sua descendência; concordância pelo sentido (F71).", "F71")
pt("31:17", "e todo povo que te amaldiçoa seja amaldiçoado", "e todo povo que te amaldiçoam sejam amaldiçoados", "F71")
pt("31:18", "e todo povo se perturbará", "e todo povo se perturbarão", "F71")
NC = "ሕዝብ, singular, com verbo no plural no ge’ez; o português segue o número do texto, concordância pelo sentido (F71)."
nota("31:17", NC, "F71"); nota("31:18", NC, "F71")
pt("46:13", "cresceu e multiplicou-se mais que nós", "cresceram e multiplicaram-se mais que nós", "F71")
nota("46:13", NC, "F71")
pt("48:14", "para perseguir atrás de Esrael, e Egziabher, nosso Amlak, lançou-o no meio do mar", "perseguiam atrás de Esrael, e Egziabher, nosso Amlak, lançou-os no meio do mar", "F71")
nota("48:14", "ይዴግኑ: perseguiam, plural, e ወረዎሙ: lançou-os, com o coletivo ሕዝብ; o português tinha para perseguir e lançou-o (F71).", "F71")
pt("49:16", "a faça no seu tempo", "a façam no seu tempo", "F71")
nota("49:16", "ይግበርዎ: a façam, plural no ge’ez com ሕዝበ ፡ ማኅበሮሙ (F71).", "F71")
pt("42:13", "para os anos de fome", "para o ano de fome", "F71")
nota("42:13", "ለዓመተ ፡ ዐባር: para o ano de fome, singular no ge’ez; o português tinha os anos (F71).", "F71")
pt("46:1", "o irmão amava o seu irmão", "o irmão amava os seus irmãos", "F71")
nota("46:1", "እኅዋሁ: os seus irmãos, plural no ge’ez (F71).", "F71")
pt("6:11", "por causa de todas as palavras da aliança", "por causa de toda a palavra da aliança", "F71")
pt("32:26", "e escreveu todas as palavras que lera e vira", "e escreveu toda a palavra que lera e vira", "F71")
nota("10:7", "ኵሎ: todos; ኵሉ sem nome não tem marca de plural e fica pelo referente, os espíritos (F71).", "F71")

# F72 e F81: notas em 50:8 e 50:12
NP = "perfeito no ge’ez; o português usa o futuro do subjuntivo, porque é frase de lei para o futuro, como em 49:15, 49:17 e 49:19 (F72)."
nota("50:8", "ዘኒ ፡ አንሥአ: quem levantar; " + NP + " ወእመኒ ፡ እምቤቱ: ou da sua casa; a fórmula disjuntiva absorve o ወ, exceção à F51 (F81).", "F72/F81")
nota("50:12", "ዘሂ ፡ አሥገረ: quem capturar; " + NP + " ወእመሂ ... ወእመሂ: seja... seja; a fórmula disjuntiva absorve o ወ, exceção à F51 (F81).", "F72/F81")

# F73 ካልእ
pt("4:5", "quem golpeia seu próximo com maldade", "quem golpeia seu companheiro com maldade", "F73")
nota("4:5", "ካልኦ: seu companheiro, como o glossário (7:22, 24:26); o português tinha próximo (F73).", "F73")
# F74 ክረምት
pt("40:11", "filho de trinta anos", "filho de trinta invernos", "F74")
pt("40:12", "sete anos de fartura", "sete invernos de fartura", "F74")
NK = "ክረምት: invernos, a estação das chuvas, que conta anos, como em 13:12 e 22:7 (F74)."
nota("40:11", NK, "F74"); nota("40:12", NK, "F74")
# F75 velhos
pt("23:16", "e os seus anciãos", "e os seus velhos", "F75")
nota("23:16", "አዕሩጊሆሙ: os seus velhos (Leslau ʾaraga, ʾaragāwi, pl. ʾaʿrug p.37/PDF89: old, old person, elder); distinto de ሊቃናት, anciãos, em 23:19 (F75).", "F75")
nota("23:19", "ሊቃናት: anciãos (Leslau liq, pl. liqānāt p.317/PDF369: chief, senior, old man, elder); distinto de አዕሩግ, velhos, em 23:16 (F75).", "F75")
# F76 se acaso
pt("42:11", "talvez adoeça", "se acaso adoecer", "F76")
pt("42:11", "talvez fique febril no caminho", "se acaso ficar febril no caminho", "F76")
nota("42:11", "እመቦ ፡ ከመ: se acaso, como 14:22 e 44:3; o português tinha talvez (F76).", "F76")
# F77: só glossário. F78 remitir
pt("41:26", "e ele afastará a ira", "e [ele] remitirá a ira", "F78")
nota("41:26", "ወየኀድግ: e [ele] remitirá; literal deixará; ኀደገ com falta ou pena é remitir (F78).", "F78")

# F80: ነገረ = contar
for u, a, b in [("1:4", "relatou-lhe a divisão", "contou-lhe a divisão"), ("4:18", "E relatou a semana", "E contou a semana"),
                ("4:18", "e relatou os sábados", "e contou os sábados"), ("4:24", "para relatar toda a obra", "para contar toda a obra"),
                ("39:18", "como Yosef lhe dissera", "como Yosef lhe contara"), ("40:12", "como Yosef dissera", "como Yosef contara"),
                ("40:12", "como lhe dissera", "como lhe contara"), ("41:16", "E disseram a Yehuda", "E contaram a Yehuda"),
                ("1:5", "que eu te disser", "que eu te contar"), ("26:3", "enquanto Yeshaq falava a Esaw", "enquanto Yeshaq contava a Esaw"),
                ("31:1", "Yaaqob falou a todas as pessoas", "Yaaqob contou a todas as pessoas"),
                ("31:15", "a palavra de Egziabher dirão com justiça", "a palavra de Egziabher contarão com justiça"),
                ("31:15", "E dirão os meus caminhos", "E contarão os meus caminhos"), ("35:5", "Dize-me, mãe", "Conta-me, mãe"),
                ("35:6", "digo-te a verdade", "conto-te a verdade"), ("36:3", "tudo quanto Egziabher disse que faria", "tudo quanto Egziabher lhe contou que faria"),
                ("30:21", "que digas aos filhos", "que contes aos filhos"), ("49:22", "que lhes digas o seu ano", "que lhes contes o seu ano")]:
    pt(u, a, b, "F80")
nota("36:3", "ነገሮ: lhe contou; o sufixo -o é objeto, que o português tinha deixado cair (F80).", "F80")

# Grupo B (regra fechada)
pt("26:28", "Abençoado será,", "Abençoado seja,", "B")
nota("26:28", "ይኩን: seja, jussivo; o português tinha será (AGENTS, passo 5).", "B")
pt("26:33", "será a tua morada", "seja a tua morada", "B")
nota("26:33", "ይኩን: seja, jussivo; o português tinha será (AGENTS, passo 5).", "B")
pt("37:12", "o forçavam a ir à frente, conduzindo-os a Yaaqob", "o forçavam a que fosse à frente [e] os conduzisse a Yaaqob", "B")
nota("37:12", "ከመ ፡ ይሖር ፡ ቅድመ ፡ ይምርሖሙ: dois subjuntivos sem conjunção, que fosse à frente [e] os conduzisse; o português tinha infinitivo e gerúndio.", "B")
pt("43:9", "e com que nos defenderemos?", "e [com] que nos defenderemos?", "B")
pt("43:11", "a mãe do teu servo, nosso pai;", "a mãe do teu servo, nosso pai, de nós;", "B")
pt("43:13", "da mão do teu servo, nosso pai;", "da mão do teu servo, nosso pai, de nós;", "B")
NL = "ለአቡነ ፡ ለነ: nosso pai, de nós; o dativo ለነ repete o possessivo e fica no português."
nota("43:11", NL, "B"); nota("43:13", NL, "B")
pt("40:4", "diante da face da fome", "por causa da fome", "glossário")
nota("40:4", "እምቅድመ ፡ ገጸ ፡ ዐባር: por causa da fome, como 42:17 e 45:8 e o glossário; literal de diante da face da fome.", "glossário")

# F79: አዘዘ = mandar; ሠርዐ fica ordenar
AZ = re.compile(r"(?:አዘዘ|አዘዝ|አዘዙ|አዘዞ|ኤዝዝ|ኤዝዘ|ኤዝዞ|ኤዝዙ|አዝዝ|አዝዘ|አዝዞ|አዝዙ|እዙዝ|አዚዝ|ኤዛዝ|አዘዛ|ኤዝዛ|እዝዝ)")
SR = re.compile(r"(?:ሠርዐ|ሠርዑ|ሠርዓ|ሥሩዕ|ሠራዒ|ሠርዕ|ሥራዕ|ሠርዖ|ሥርዕ|ሠርዒ|ሠራዕ|ሠሪዕ)")
V = re.compile(r"\b([Oo])rden(?!aç|anç|s\b)(\w*)")
def mand(m): return ("M" if m.group(1) == "O" else "m") + "and" + m.group(2)
pt("5:19", "como foi ordenado a respeito dele", "como foi mandado a respeito dele", "F79")
pt("30:21", "e te ordenei que", "e te mandei que", "F79")
nota("5:19", "እዙዝ: mandado (አዘዘ), e ዘሥሩዕ: o que foi ordenado (ሠርዐ); duas raízes, duas palavras (F79).", "F79")
for c in range(1, 51):
    reg(f"{c}:1") if c > 1 else reg("1:1")
    for r in docs[c]["registros"]:
        ws = r["geez"].replace("።", " ").replace("፡", " ").split()
        a = any(AZ.search(w) and "ትእዛዝ" not in w for w in ws); s = any(SR.search(w) for w in ws)
        if not a or s: continue
        for campo in ("portugues", "nota_titulo"):
            v = V.sub(mand, r[campo])
            if v != r[campo]:
                ap.append({"decisao": "F79", "unidade": r["unidade"], "campo": campo, "antigo": r[campo], "novo": v}); r[campo] = v

for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
from collections import Counter
print(len(ap), Counter(a["decisao"] for a in ap))

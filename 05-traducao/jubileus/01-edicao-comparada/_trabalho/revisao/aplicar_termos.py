# Aplica as unificações de termos da varredura B (F49) aos dados e às pendências.
# Cada troca: (versículo, campo, texto antigo, texto novo). O texto antigo tem de
# aparecer exatamente uma vez no campo; senão o script para sem gravar nada.
# Registra tudo em termos-aplicados.json para a conferência.
import json, sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent
P = "portugues"; N = "nota"
T = [
 # ፈነወ: enviar; despedir quando é mandar embora (send away), como 17:8, 17:17, 29:12
 ("3:26", P, "e os mandou embora do jardim", "e os despediu do jardim"),
 ("3:26", N, "Mandou embora mantém fnw", "Despediu mantém fnw (send away, Leslau fannawa p.163/PDF215), como 17:8"),
 ("3:29", P, "E mandou embora do jardim", "E despediu do jardim"),
 ("37:3", P, "meu pai me mandou caçar", "meu pai me enviou a caçar"),
 ("37:6", P, "e mandemos a Aram", "e enviemos a Aram"),
 ("37:9", P, "E mandaram a Aram", "E enviaram a Aram"),
 ("41:14", P, "E Yehuda mandou o cabrito", "E Yehuda enviou o cabrito"),
 ("41:18", P, "ela mandou ao seu sogro", "ela enviou ao seu sogro"),
 ("42:4", P, "e mandou os seus dez filhos", "e enviou os seus dez filhos"),
 ("42:4", P, "mas Benyam não mandou", "mas Benyam não enviou"),
 ("42:6", P, "os nove irmãos dele mandou", "os nove irmãos dele enviou"),
 ("42:6", N, "a perda de mandou", "a perda de enviou"),
 ("42:12", P, "temeu mandá-lo", "temeu enviá-lo"),
 ("42:17", P, "se não o mandasse com eles", "se não o enviasse com eles"),
 ("42:19", P, "Manda-o conosco", "Envia-o conosco"),
 ("42:20", P, "E mandou-o com eles", "E enviou-o com eles"),
 ("42:22", P, "E mandou-o para a sua casa", "E enviou-o para a sua casa"),
 ("42:25", P, "e manda-os", "e envia-os"),
 ("43:18", P, "Egziabher mandou-me primeiro", "Egziabher enviou-me primeiro"),
 ("43:18", N, "mandou-me primeiro, literal", "enviou-me primeiro, literal"),
 ("43:22", P, "também mandou vestes", "também enviou vestes"),
 ("43:22", P, "e mandou-os", "e enviou-os"),
 ("43:24", P, "os carros que Yosef mandara", "os carros que Yosef enviara"),
 ("44:9", P, "E Esrael mandou adiante", "E Esrael enviou adiante"),
 # ሐነጸ: construir (Leslau ḥanaṣa p.238/PDF290: build, construct, erect)
 ("3:5", P, "Edificou carne no lugar dela e edificou a mulher", "Construiu carne no lugar dela e construiu a mulher"),
 ("3:5", N, "Mantido edificou nas duas ocorrências", "Mantido construiu nas duas ocorrências, como ሐነጸ em todo o livro"),
 ("4:9", P, "foram edificadas casas", "foram construídas casas"),
 ("4:9", P, "Qayan edificou uma cidade", "Qayan construiu uma cidade"),
 ("14:22", P, "se acaso eu edificar para ti", "se acaso eu construir para ti"),
 ("24:23", P, "E edificou ali um altar", "E construiu ali um altar"),
 ("24:23", P, "seu pai, edificara", "seu pai, construíra"),
 ("24:23", N, "que Abreham edificara", "que Abreham construíra"),
 ("24:23", N, "que Abraham tinha edificado antes", "que Abraham tinha construído antes"),
 ("25:21", P, "seja edificado o seu santuário", "seja construído o seu santuário"),
 # አሕዛብ: nações (plural de ሕዝብ, povo; Leslau ḥəzb p.253/PDF305)
 ("2:31", P, "todos os povos e nações", "todo povo e nações"),
 ("40:8", P, "julgava todos os povos da terra", "julgava todas as nações da terra"),
 ("42:3", P, "vendeu aos povos da terra", "vendeu às nações da terra"),
 ("43:23", P, "para todos os povos da terra", "para todas as nações da terra"),
 ("45:9", P, "E Yosef deu aos povos que", "E Yosef deu às nações que"),
 ("45:9", N, "ለአሕዛብ: aos povos, plural", "ለአሕዛብ: às nações, plural, como em todo o livro"),
 ("48:12", P, "multidão dos povos do Gebts", "multidão das nações do Gebts"),
 ("48:12", N, "dos povos do Gebts, plural", "das nações do Gebts, plural, como em todo o livro"),
 # ሠረወ: extirpar (Leslau śarrawa p.535/PDF587: extirpate, eradicate, root out)
 ("21:22", P, "e te arrancará da terra", "e te extirpará da terra"),
 ("22:20", P, "[é] para ser arrancada da terra", "[é] para ser extirpada da terra"),
 ("24:29", P, "o povo justo os arrancará", "o povo justo os extirpará"),
 ("24:29", N, "ይሠርዎሙ: os arrancará", "ይሠርዎሙ: os extirpará"),
 ("24:29", N, "que os arranque, leitura", "que os extirpe, leitura"),
 ("24:30", P, "para o arrancamento e", "para a extirpação e"),
 ("30:6", P, "para que os arrancassem pela espada", "para que os extirpassem pela espada"),
 ("30:6", N, "ይሠርውዎሙ: os arrancassem", "ይሠርውዎሙ: os extirpassem"),
 ("30:7", P, "e seja arrancada de Esrael", "e seja extirpada de Esrael"),
 ("30:10", P, "senão que seja arrancado do meio", "senão que seja extirpado do meio"),
 ("30:22", P, "os que são arrancados da terra", "os que são extirpados da terra"),
 ("31:17", P, "sejam arrancados e pereçam; quem", "sejam extirpados e pereçam; quem"),
 ("31:17", N, "sejam arrancados e pereçam; o mesmo par", "sejam extirpados e pereçam; o mesmo par"),
 ("31:20", P, "sejam arrancados e pereçam da terra", "sejam extirpados e pereçam da terra"),
 ("33:13", P, "e arrancá-lo do meio", "e extirpá-lo do meio"),
 ("33:13", N, "ለተሠርዎቱ: arrancá-lo", "ለተሠርዎቱ: extirpá-lo"),
 ("33:17", P, "que sejam arrancados os dois", "que sejam extirpados os dois"),
 ("33:19", P, "nem sejam arrancados da terra", "nem sejam extirpados da terra"),
 ("35:14", P, "dos que são arrancados de debaixo", "dos que são extirpados de debaixo"),
 ("36:6", P, "que não será arrancada por", "que não será extirpada por"),
 ("37:6", P, "e arranquemo-lo da terra", "e extirpemo-lo da terra"),
 ("37:23", P, "Sê arrancado tu, e sejam arrancados os teus filhos", "Sê extirpado tu, e sejam extirpados os teus filhos"),
 ("37:23", N, "ተሠረው: sê arrancado", "ተሠረው: sê extirpado"),
 ("41:27", P, "e não serão arrancados", "e não serão extirpados"),
 ("41:27", N, "ኢይሤረዉ: não serão arrancados", "ኢይሤረዉ: não serão extirpados"),
 ("49:9", P, "seja desarraigado esse homem", "seja extirpado esse homem"),
 ("49:9", N, "ይሠረው: seja desarraigado", "ይሠረው: seja extirpado"),
 # ረከበ: achar (Leslau rakaba p.469/PDF521: find); encontrar fica para ተራከበ, meet (1:15)
 ("3:3", P, "e não encontrou para si", "e não achou para si"),
 ("3:3", N, "ele não encontrou para si", "ele não achou para si"),
 ("3:3", N, "não havia quem encontrasse", "não havia quem achasse"),
 ("3:3", N, "lê-se não encontrou ninguém", "lê-se não achou ninguém"),
 ("16:16", P, "e encontramos Sara grávida", "e achamos Sara grávida"),
 ("21:10", P, "Pois assim encontrei escrito", "Pois assim achei escrito"),
 ("23:4", P, "tendo ido, encontraram Abreham", "tendo ido, acharam Abreham"),
 ("23:4", N, "encontraram o cadáver", "acharam o cadáver"),
 ("38:5", P, "todo o que encontraram diante", "todo o que acharam diante"),
 ("41:10", P, "encontrou-a e tomou-a", "achou-a e tomou-a"),
 # ተምዐ: irar-se, como o nome መዓት, ira; ተቈጥዐ: encolerizar-se, como ቍጥዓ, cólera (Leslau p.325/PDF377)
 ("3:23", P, "e se indignou com ela para sempre. Também se indignou com a mulher", "e irou-se contra ela para sempre. Também se irou contra a mulher"),
 ("3:23", N, "tamaʿʿa é indignar-se", "tamaʿʿa é irar-se, como o nome መዓት, ira"),
 ("5:6", P, "indignou-se muito", "irou-se muito"),
 ("47:12", P, "E ele irou-se e indignou-se", "E ele irou-se e encolerizou-se"),
 ("47:12", N, "irou-se e indignou-se, dois verbos", "irou-se e encolerizou-se, dois verbos"),
 # ዓለማት: eras (Leslau ʿālam p.61/PDF113, pl. ʿālamāt; o verbete não dá age, a forma é de trabalho)
 ("1:27", P, "pelos séculos dos séculos", "pelas eras das eras"),
 ("31:13", P, "o Senhor de todos os séculos, a ti e a teus filhos, por todos os séculos", "o Senhor de todas as eras, a ti e a teus filhos, por todas as eras"),
 ("31:13", N, "ዓለማት: séculos", "ዓለማት: eras"),
 ("31:13", N, "e o português dá séculos nas duas", "e o português dá eras nas duas, como em 2:1 e 22:9"),
 ("31:14", P, "por todos os séculos", "por todas as eras"),
 ("31:16", P, "por todos os séculos", "por todas as eras"),
 ("32:21", P, "em todos os séculos", "em todas as eras"),
 ("32:21", N, "em todos os séculos", "em todas as eras"),
 # አርዌ / አራዊት: animal selvagem (Leslau ʾarwe p.40/PDF92), como 2:13 a 23:18
 ("34:13", P, "Uma fera cruel devorou", "Um animal selvagem cruel devorou"),
 ("34:13", N, "fera cruel (Leslau", "animal selvagem cruel (Leslau"),
 ("37:18", P, "nem para as feras da terra", "nem para os animais selvagens da terra"),
 ("44:4", P, "para todas as feras, e para os animais,", "para todos os animais selvagens, e para os animais domésticos,"),
 ("50:12", P, "seja fera e ave", "seja animal selvagem e ave"),
 ("50:12", N, "አርዌ: fera (ʾarwe", "አርዌ: animal selvagem (ʾarwe"),
 # ጠብሐ: abater (Leslau ṭabḥa p.585/PDF637: slaughter, slay, kill); ዘብሐ fica degolar
 ("49:1", P, "que o imoles antes", "que o abatas antes"),
 ("49:1", N, "ጠብሐ: imolar", "ጠብሐ: abater, como 7:30 e 22:3"),
 ("49:12", P, "E não convém imolá-la", "E não convém abatê-la"),
 ("49:12", N, "o seu imolar", "o seu abater"),
 ("49:18", P, "e imolem-na diante", "e abatam-na diante"),
 ("49:19", P, "e imolem a Paska", "e abatam a Paska"),
 ("49:19", N, "vão e imolem", "vão e abatam"),
 # ቀጽዐ: prostrar (Leslau qaṣʿa p.449/PDF501: humiliate, bend, make fall to the ground), para não repetir abater
 ("43:12", P, "e abateremos o nosso pai", "e prostraremos o nosso pai"),
 ("43:12", N, "ንቀጽዕ: abateremos", "ንቀጽዕ: prostraremos"),
 # ዘመድ: família (Leslau zamad p.638/PDF690), como 25:3 e 40:9; ትዝምድ: linhagem
 ("15:14", P, "extirpada da sua parentela", "extirpada da sua família"),
 ("25:5", P, "e da minha parentela", "e da minha linhagem"),
 ("25:5", N, "ትዝምድ: parentela", "ትዝምድ: linhagem, como 4:18 e 39:2"),
 # አማልክት: deuses quando o referente não é o Amlak de Esrael (regra do glossário, 1:17)
 ("8:20", P, "o Amlak dos amlaks", "o Amlak dos deuses"),
 ("23:1", P, "o Amlak dos amlaks", "o Amlak dos deuses"),
]

dados = {}
for p in sorted(W.glob("jubileus-??-dados.json")):
    dados[p] = json.loads(p.read_text(encoding="utf-8"))
idx = {r["unidade"]: (p, r) for p, d in dados.items() for r in d["registros"]}
pend = {}
for p in sorted(W.glob("jubileus-??-pendencias.json")):
    pend[p] = json.loads(p.read_text(encoding="utf-8"))

log, erros = [], []
for u, campo, old, new in T:
    p, r = idx[u]
    n = r[campo].count(old)
    if n != 1:
        erros.append(f"{u} {campo}: {n} ocorrências de {old!r}")
        continue
    r[campo] = r[campo].replace(old, new)
    log.append({"unidade": u, "campo": campo, "antes": old, "depois": new})
    if campo == P:
        for pp, lst in pend.items():
            for it in lst:
                if it.get("unidade") == u and old in it.get("proposta", ""):
                    it["proposta"] = it["proposta"].replace(old, new)
                    log[-1]["pendencia"] = pp.name
if erros:
    print("\n".join(erros)); sys.exit(1)
for p, d in dados.items():
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for p, d in pend.items():
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
Path(__file__).with_name("termos-aplicados.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(log), "trocas aplicadas em", len({x['unidade'] for x in log}), "versículos")

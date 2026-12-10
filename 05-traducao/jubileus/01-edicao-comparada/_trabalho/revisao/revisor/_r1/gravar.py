import json,io
T=r"C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada/_trabalho/"
R=T+"revisao/revisor/"
P=[]
def p(u,tipo,campo,antigo,novo,motivo,ev,conf):
    P.append({"unidade":u,"frente":"R","tipo":tipo,"campo":campo,"antigo":antigo,"novo":novo,"motivo":motivo,"evidencia":ev,"confianca":conf})

p("2:20","palavra acrescentada","portugues","e eu a registrei","e a registrei",
  "ወጸሐፍክዎ não traz pronome independente (አነ); o sujeito está só na desinência do verbo. O livro reserva eu para አነ escrito (7:27 እሬኢ ፡ አነ, eu vejo). O eu daqui não tem palavra no ge’ez e não está entre colchetes.",
  "CSCO510 p.12/PDF29 linhas 1-2 (imagem aberta): ወጸሐፍክዎ ፡ ሊተ, sem አነ.","baixa")
p("2:20","palavra acrescentada","portugues","E eu lhes farei conhecer","E lhes farei conhecer",
  "እኤምሮሙ sem አነ: mesmo caso do item anterior.",
  "CSCO510 p.12/PDF29 linha 3 (imagem aberta): ወዕለታተ ፡ ሰንበታት ፡ እኤምሮሙ.","baixa")
p("3:31","termo","portugues","nas tábuas a todos os que","nas tábuas sobre todos os que",
  "A preposição é ላዕለ (sobre, contra), não ለ (a, para): ተአዘዘ ... ላዕለ ፡ ኵሎሙ, foi ordenado sobre todos. O livro verte ላዕለ ፡ ኵሎሙ por sobre/contra em 4:22, 30:4 e 40:9; só aqui virou a.",
  "CSCO510 p.21/PDF38 linhas 4-5 (imagem aberta): ውስተ ፡ ጽላት ፡ ላዕለ ፡ ኵሎሙ.","média")
p("7:27","forma verbal","portugues","depois da minha morte","depois que eu morrer",
  "እምድኅረ ፡ ሞትኩ: ሞትኩ é verbo, perfeito da primeira pessoa do singular, não o substantivo ሞት com sufixo. Em 24:16 a mesma construção (እምድኅረ ፡ ሞተ ፡ አብርሃም) ficou depois que Abreham morreu. Fora da amostra, o mesmo caso em 6:38 e 35:9 (እምድኅረ ፡ ሞትከ, depois da tua morte).",
  "CSCO510 p.47/PDF64 linha 11 (imagem aberta): እምድኅረ ፡ ሞትኩ ፡ ትክዕዉ.","média")
p("8:10","achado sem troca","portugues","","",
  "በቀዳሚ ፡ ዓመት ፡ ዘአሐዱ ፡ ሱባዔ: o texto tem primeiro (ቀዳሚ) para o ano e um (አሐዱ, cardinal) para a semana; o português dá primeiro ... primeira para os dois e a nota não registra a diferença. Sem proposta de troca: da semana um é possível, mas o cardinal por ordinal é uso corrente; fica para decisão ou para a nota.",
  "Transcrição do registro (jubileus-08-dados.json); imagem do versículo não aberta por este revisor (a nota cita CSCO510 p.52/PDF69).","baixa")
p("9:5","achado sem troca","portugues","","",
  "Arara (አራራ) aparece sem nome tradicional entre parênteses, e é a única ocorrência desta grafia no livro (as outras são Ararat, 5:28, 7:1, 8:21, 10:15, 10:19 na contagem do português). Os outros nomes de grafia dupla recebem o nome tradicional em cada forma (Seboem e Soboem, Gomor e Gamora; F57, F58). Conferir se cabe Arara (Ararate). Não proponho a troca porque a identificação de Arara com Ararat não está dita na nota.",
  "Busca por script nos 50 arquivos de dados; imagem de 9:5 não aberta por este revisor (a nota cita CSCO510 p.58/PDF75).","baixa")
p("10:7","achado sem troca","portugues","","",
  "ኵሎ é singular (acusativo de ኵሉ: tudo, cada um); todos corresponderia a ኵሎሙ, que é a leitura dos mss. 21 e 63 no aparato, não a do texto. Sem troca proposta: todos pode valer como coletivo; cabe ao menos uma linha na nota, que hoje diz sem escolha difícil.",
  "CSCO510 p.61/PDF78 linha 8 (imagem aberta): ከመ ፡ ንእስር ፡ ኵሎ; aparato de 10:7 na mesma página: ኵሎ] -ሎሙ 21 63.","baixa")
p("15:11","palavra caída","portugues","entre mim e vós","entre mim e entre vós",
  "ማእከሌየ ፡ ወማእከሌክሙ: a preposição ማእከለ está repetida (entre mim e entre vós) e a segunda caiu. A regra do projeto é manter a preposição repetida (AGENTS, passo 5; glossário, ሎቱ ፡ ወለውሉዱ, L083). Em 15:9 a terceira ማእከለ ficou (e entre a tua descendência), mas a segunda também caiu. Fora da amostra, o mesmo em 1:5, 15:4 e 15:9 (ማእከሌየ ፡ ወማእከሌከ, entre mim e ti).",
  "CSCO510 p.88/PDF105 linha 10 (imagem aberta): ማእከሌየ ፡ ወማእከሌክሙ; aparato de 15:11 traz os dois lemas, ማእከሌየ e ወ(ማእከሌክሙ).","média")
p("15:11","achado sem troca","portugues","","",
  "ተከሰቡ (duas vezes) é o imperativo plural de ተከስበ, passivo-reflexivo (ser circuncidado, circuncidar-se); o ativo aparece logo em 15:12, ትከስብዎ. O português dá o ativo circuncidai nas duas vezes, e a nota não diz. Literal: circuncidai-vos [quanto a] todo o vosso macho e circuncidai-vos [quanto ao] vosso prepúcio. Sem troca proposta, porque a frase com o acusativo pede decisão de redação; cabe ao menos registrar a voz na nota.",
  "CSCO510 p.88/PDF105 linha 9 (imagem aberta): ተከሰቡ ፡ ኵሎ ፡ ሮስክሙ ፡ ወተከሰቡ ፡ ቍልፈተክሙ; linha 11: ትከስብዎ. Leslau kasaba I p.295/PDF347, coluna direita (imagem aberta): takasba, passive, reflexive.","média")
p("15:11","achado sem troca","nota","","",
  "A nota diz só sem escolha difícil, mas ሮስ (macho) é palavra rara e esta é a sua primeira ocorrência no livro (depois 15:12 e 15:14); o glossário registra ሮስ só em 47:2 e diz que a palavra corrente é ተባዕት. Cabe citar ሮስ na nota de 15:11 e acrescentar 15:11-14 à entrada do glossário.",
  "CSCO510 p.88/PDF105 linha 9 (imagem aberta): ሮስክሙ, e lema ሮስክሙ no aparato. GLOSSARIO.md, entrada ሮስ (Leslau ros p.477/PDF529, página não aberta por este revisor).","média")
p("17:18","termo","portugues","e não tardou em fazê-lo","nem tardou em fazê-lo",
  "ወኢጐንደየ vem logo depois de outra negação (ወኢተአንተለ): pela convenção da revisão (F51, ወ depois de negação = nem), como em 5:16 (ወኢኮነ ... ወኢኮነ, não é ... nem é; ኢይነሥእ ... ወኢይትሜጠው, não faria ... nem receberia). O primeiro e não (ወኢተአንተለ, depois de afirmação) fica.",
  "CSCO510 p.102/PDF119 linha 3 (imagem aberta): ወኢተአንተለ ፡ ነፍሱ ፡ ወኢጐንደየ ፡ ገቢሮቶ.","média")
p("20:9","achado sem troca","portugues","","",
  "እክለከ está como o teu pão. O glossário fixa እክል como mantimento (42:25, 45:8-12), e o livro tem ainda grão (15:2) e alimento (31:16): quatro palavras portuguesas para a mesma palavra. O Leslau admite pão (food, bread, corn, grain), então não é erro de sentido; é ponto de coerência do glossário, para decisão.",
  "CSCO510 p.113/PDF130 linha 7 (imagem aberta): እክለከ ፡ ወማየከ. Leslau ʾəkl p.15/PDF67, coluna direita (imagem aberta): food, bread, corn, grain, fodder, bait, produce of the field.","baixa")
p("20:9","achado sem troca","portugues","","",
  "ወስግዱ ፡ ሎቱ (prostrai-vos a ele) e በቅድሜሁ (diante dele) saem os dois como diante dele no mesmo versículo; ሎቱ não é ቅድመ. O livro verte ሰገደ ፡ ለ por prostrar-se diante de em quase todo lugar (19:6, 20:8, 31:22, 36:5), mas por prostrar-se a em 11:4 e 11:16. Ponto de coerência, sem troca proposta.",
  "CSCO510 p.113/PDF130 linhas 2 e 4 (imagem aberta): ወስግዱ ፡ ሎቱ ፡ ወትረ; በቅድሜሁ.","baixa")
p("21:18","termo","portugues","; e não comas sangue algum","; nem comas sangue algum",
  "ወኢትብላዕ depois de ወኢትብልዑ: mesma convenção de 17:18 (ወ depois de negação = nem). Confiança baixa porque há uma oração de causa (እስመ ...) entre as duas negações.",
  "CSCO510 p.117/PDF134 linhas 12-14 (imagem aberta): ወኢትብልዑ ፡ እንከ ፡ ደመ ... ወኢትብላዕ ፡ ምንተኒ ፡ ደመ.","baixa")
p("22:28","palavra acrescentada","portugues","com o que [há] em todo o meu coração e com o que [há] na minha misericórdia","o que [é] com todo o meu coração e o que [é] com a minha misericórdia",
  "ዘበኵሉ ፡ ልብየ ፡ ወዘበምሕረትየ: há um só በ em cada membro, e o português o dá duas vezes (com ... em; com ... na); o primeiro com não tem palavra no ge’ez e não está entre colchetes. ዘ é o relativo que retoma ወልድየ (meu filho, o que ...), e በኵሉ ፡ ልብ é a mesma expressão do versículo anterior, 22:27 በኵሉ ፡ ልቡ, com todo o seu coração. A troca proposta mantém com para በ, como em 22:27; a redação exata fica para decisão, e a nota precisaria de uma linha sobre ዘ.",
  "CSCO510 p.124/PDF141 linhas 13-14 (imagem aberta): ወልድየ ፡ ዘበኵሉ ፡ ልብየ ፡ ወዘበምሕረትየ ፡ በእለ; linha 10: ወባረኮ ፡ በኵሉ ፡ ልቡ.","média")

# conferencia: antigo ocorre uma vez no campo
erros=[]
cache={}
for x in P:
    c=int(x["unidade"].split(":")[0])
    if c not in cache:
        cache[c]={r["unidade"]:r for r in json.load(open(T+"jubileus-%02d-dados.json"%c,encoding="utf-8"))["registros"]}
    r=cache[c].get(x["unidade"])
    if r is None: erros.append(x["unidade"]+" sem registro"); continue
    if x["antigo"]:
        n=(r.get(x["campo"]) or "").count(x["antigo"])
        if n!=1: erros.append("%s antigo ocorre %d vezes: %s"%(x["unidade"],n,x["antigo"]))
    for k in ("antigo","novo","motivo","evidencia"):
        if "\u2014" in x[k]: erros.append(x["unidade"]+" travessao")
json.dump(P,io.open(R+"propostas-R1.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)

sem=["1:27","4:31","5:16","6:10","11:12","12:18","13:23","14:5","16:15","18:19","19:2","23:5","24:16","25:15"]
m=["# Propostas do revisor 1 (amostra-1.md, capítulos 1 a 25)","",
"Data: 10/12/2026. Revisor independente, etapa 15 da revisão F49. %d registros: %d com troca proposta e %d achados sem troca."%(len(P),sum(1 for x in P if x["antigo"]),sum(1 for x in P if not x["antigo"])),""]
for i,x in enumerate(P,1):
    m+=["## %d. %s: %s (confiança %s)"%(i,x["unidade"],x["tipo"],x["confianca"]),"","Campo: "+x["campo"],""]
    if x["antigo"]: m+=["Antigo: "+x["antigo"],"","Novo: "+x["novo"],""]
    m+=["Motivo: "+x["motivo"],"","Evidência: "+x["evidencia"],""]
m+=["## Unidades sem achado","",", ".join(sem)+".","",
"Nessas, o ge’ez do registro foi percorrido palavra por palavra contra o português (cada ወ, preposições repetidas, partículas, sufixos, pessoa, número, tempo e voz) e a nota e o título conferem com o português atual.","",
"## Páginas abertas (imagem lida)","",
"CSCO510, página inteira ou metade: p.12/PDF29 (2:20); p.20/PDF37, metade de baixo (só aparato); p.21/PDF38 (3:31); p.47/PDF64 (7:27); p.48/PDF65 (aberta para localizar 7:27); p.88/PDF105 (15:11, texto e aparato); p.89/PDF106 (aberta para localizar 15:11); p.102/PDF119 (17:18); p.113/PDF130 (20:9); p.124/PDF141 (22:28).","",
"CSCO510, recorte da faixa do versículo: p.28/PDF45 (4:31); p.36/PDF53 (6:10); p.61/PDF78 (10:7, texto e aparato); p.83/PDF100 (14:5); p.95/PDF112 (16:15); p.105/PDF122 (18:19 e 19:2); p.117/PDF134 (21:18). Nesses sete versículos a transcrição do registro confere com o impresso, letra por letra, no que li.","",
"CSCO510, só o aparato do versículo: p.6/PDF23 (1:27); p.75/PDF92 (12:18); p.141/PDF158 (25:15). Os lemas do aparato conferem com as palavras do registro; o corpo do texto desses três versículos não foi aberto.","",
"Leslau: p.295/PDF347, coluna direita (kasaba I); p.15/PDF67, coluna direita (ʾəkl).","",
"## O que não foi conferido","",
"- Corpo do texto impresso de 1:27, 5:16, 12:18, 23:5 e 25:15 (o recorte automático não achou o versículo ou caiu no aparato); de 8:10, 9:5, 11:12, 13:23 e 24:16 (a revisão anterior já os tinha conferido com ampliação; não reabri). Nessas dez unidades a leitura foi só contra a transcrição do registro.",
"- CSCO511 (inglês) não foi aberto em nenhuma unidade.",
"- Leslau: não reabri as páginas citadas nas notas (p.205, 458, 25, 12, 231, 561, 566, 642, 33, 197, 489, 171, 309, 409, 140, 477); as citações das notas ficam por conta da revisão anterior.",
"- As ocorrências fora da amostra citadas nos motivos (1:5, 6:38, 15:4, 15:9, 35:9 e outras) foram achadas por busca nos arquivos de dados, sem imagem.",
"- A convenção nem depois de negação (17:18, 21:18) foi tirada de INSTRUCOES.md e do uso em 5:16; o livro não a aplica em todo lugar, e não medi quantos casos há.",""]
io.open(R+"propostas-R1.md","w",encoding="utf-8").write("\n".join(m))
print(len(P),"registros; erros:",erros)
txt="\n".join(m)+json.dumps(P,ensure_ascii=False)
print("travessao:", "\u2014" in txt)

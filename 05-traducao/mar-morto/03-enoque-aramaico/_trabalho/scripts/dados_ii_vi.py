# Dados das colunas ii-vi de 4Q201 (lote da etapa 6). Editar aqui e rodar gerar_colunas.py.
# {J:chave} remete a jastrow.json (página impressa e PDF do verbete aberto em imagem).

DATA = "10/12/2026"
ESTADO = "rascunho conferido (lote ii-vi); estilo da coluna i aprovado por Walber (F86); dúvidas [?] e aprovação filológica pendentes"
CONVENCOES = (
    "- Convenções: aramaico acima do português; [...] lacuna; [palavras] restauração da edição ou palavra "
    "acrescentada; [?] dúvida; vacat, espaço em branco. Palavra com a maior parte restaurada vai inteira entre "
    "colchetes. ... fora de colchetes: letras ilegíveis (Study Edition). ‹ › no aramaico e no português: letra ou "
    "palavra escrita acima da linha pelo copista. {letra}: letra cancelada pelo copista, não traduzida. (palavra) no "
    "aramaico e no português: correção ou acréscimo da Study Edition; a palavra que vem antes, quando há, é a do rolo."
)

COLUNAS = {}

# ---------------------------------------------------------------- coluna ii
COLUNAS["ii"] = {
    "versos": "2:1-5:6",
    "pdf": [425],
    "impressas": [400],
    "impressas_txt": "p. 400 / PDF 425",
    "milik": "transcrição diplomática p. 340-341 / PDF 355-356; comentário p. 145-149 / PDF 160-164",
    "milik_diplomatica": "p. 340-341 / PDF 355-356",
    "unidade": "coluna ii do rolo, 17 linhas com palavras e um intervalo de lacuna (18-27). A superfície está gasta, sobretudo à direita (Milik p. 147 / PDF 162).",
    "linhas": [
        {"numero": "1", "versos": "2:1-2",
         "milik": "]ן ולא מעב[רין ]בסרכן ח[זו] לארעה וא[תבו]ננו בעבד‹ה›",
         "analise": "[…]ן: fim de palavra perdida; só o nun. ולא: e não. מעב[רין: Afel particípio masculino plural de עבר, fazem passar, transgridem; {J:abar}; מעב conservado, רין restaurado. בסרכן: ב, nome סרך, ordem, com -ן, lido como sufixo de terceira pessoa plural, em sua ordem, N2; {J:serakh}. ח[זו]: Peal imperativo plural de חזי, vede; só o ḥet conservado. לארעה: ל, que marca o objeto de vede, e ארעה, a terra, enfático com he. וא[תבו]ננו: ו e Ithpolel imperativo plural de בין, e atentai; {J:bin}; תבו restaurado. בעבד‹ה›: ב e nome עבד, obra; o he foi escrito acima da linha pelo copista (Study Edition e Milik). O he final pode ser sufixo de terceira pessoa feminina (sua obra, a da terra) ou o enfático do rolo (a obra), N2; {J:obad}.",
         "pt": "[...] e não [transgridem] em sua ordem. [Vede] a terra e atentai na ‹sua› obra",
         "conf": "ולא: e não, o e mantido. מעב[רין: [transgridem], particípio, presente; metade das letras restaurada, entre colchetes. בסרכן: em sua ordem, com o em de ב. ח[זו]: [Vede], imperativo plural. לארעה: a terra; o ל marca o objeto e não tem palavra própria no português (N2). וא[תבו]ננו: e atentai, o e mantido; a maior parte conservada. בעבד‹ה›: na sua obra, com o em de ב; leitura do he em N2."},
        {"numero": "2", "versos": "2:2-3",
         "milik": "לא]חרנה דמ[נ]ד[עם לא ל]אשניה וכל מתח[ז]א [ ] חזו לדגלי",
         "analise": "[מן קדמיה לא]חרנה: do primeiro ao último; restaurado até o alef; חרנה conservado, de אחרן, último, enfático; {J:acharan}. דמ[נ]ד[עם: ד, que, e מנדעם, alguma coisa; ד, מ e o segundo ד conservados, נ e עם restaurados; {J:mindaam}. [לא ל]אשניה: não, e ל com o infinitivo Afel de שני, mudar; {J:shena}; אשניה conservado. A construção é que não há coisa alguma a mudar. וכל: e tudo. מתח[ז]א: Ithpeel particípio de חזי, é visto, aparece; {J:chaza}; o zayin restaurado. [לכן]: a vós, restauração da edição. חזו: vede. לדגלי: ל do objeto e plural construto de דגל, sinais de; {J:degel}.",
         "pt": "[do primeiro ao] último, que [não há coisa alguma a] mudar, e tudo é visto [para vós]. Vede os sinais de",
         "conf": "לא]חרנה: último, conservado na maior parte; [do primeiro ao] cobre o restaurado מן קדמיה ל. דמ[נ]ד[עם לא ל]אשניה: que [não há coisa alguma a] mudar; o há foi acrescentado para fechar a frase e está dentro do colchete da restauração; mudar é infinitivo (אשניה conservado). וכל: e tudo, o e mantido. מתח[ז]א: é visto, particípio passivo. [לכן]: [para vós]. חזו: Vede, imperativo plural. לדגלי: os sinais de."},
        {"numero": "3", "versos": "2:3",
         "milik": "…] … י … עליה ובדגלי שתוא ד[כל ] ארעא",
         "analise": "[קיטה …]: verão, restauração da edição. …: letras ilegíveis, sem leitura na edição; Milik vê um iod. עליה: על com sufixo; a forma serve à terceira pessoa feminina, sobre ela, e o rolo também escreve sufixos com he; o referente está perdido. ובדגלי: ו, ב e plural construto de דגל, e nos sinais de. שתוא: inverno, enfático com alef; {J:sitwa}. ד[כל]: ד, que, e כל restaurado. ארעא: a terra, aqui com alef enfático, ao lado de ארעה da linha 1; as duas grafias ficam como estão.",
         "pt": "[verão ...] ... sobre ela, e nos sinais do inverno, que [toda] a terra",
         "conf": "[קיטה …]: [verão ...]. …: ..., ilegível. עליה: sobre ela. ובדגלי: e nos sinais de, o e e o em mantidos. שתוא: do inverno. ד[כל]: que [toda]. ארעא: a terra."},
        {"numero": "4", "versos": "2:3-3:1",
         "milik": "ו]עננה מטרה שפכין חזו דכל איל[ניה] כלהן מיבישין",
         "analise": "[תתמלא מין ו]: se encherá de água, e; restauração. עננה: nome ענן, nuvem, singular enfático com he, sujeito coletivo do plural שפכין (Milik p. 148 / PDF 163); {J:anan}. מטרה: a chuva, enfático. שפכין: Peal particípio masculino plural de שפך, derramam; {J:shefakh}. חזו: vede. דכל: ד, que, e כל, todas. איל[ניה]: árvores, plural enfático; איל conservado, ניה restaurado. כלהן: todas elas, כל com sufixo -הן. מיבישין: particípio plural de יבש com prefixo מ, de tema derivado; {J:yevesh}.",
         "pt": "[se encherá de água, e] as nuvens derramam a chuva. Vede que todas [as árvores], todas elas, estão secas",
         "conf": "[תתמלא מין ו]: [se encherá de água, e]. עננה: as nuvens; singular coletivo no aramaico, plural no português por causa do verbo plural (N4). מטרה: a chuva. שפכין: derramam, particípio, presente. חזו: Vede. דכל: que todas. איל[ניה]: [as árvores], metade restaurada. כלהן: todas elas. מיבישין: estão secas; o estão vem do particípio (N4)."},
        {"numero": "5", "versos": "3:1",
         "milik": "]מן ארבעת עסר אילני[ן] דעליהן מתקימי‹ן›",
         "analise": "[… ברא]: exceto, restauração; ברא é fora. מן: de, conservado. ארבעת עסר: catorze. אילני[ן]: árvores, plural absoluto; o nun final restaurado. דעליהן: ד, que, e plural de עלה, folha, com sufixo -הן, cujas folhas; {J:aleh}. A segmentação על + יהן, sobre elas, também é possível na escrita, mas o sujeito de מתקימין pede um nome (N5). מתקימי‹ן›: Ithpaal particípio plural de קום, se mantêm; o nun final foi escrito acima da linha pelo copista; {J:qum}.",
         "pt": "[... fora] de catorze árvores cujas folhas se mantêm,",
         "conf": "[ברא]: [fora]. מן: de, mantido. ארבעת עסר: catorze. אילני[ן]: árvores. דעליהן: cujas folhas. מתקימי‹ן›: se mantêm, particípio, presente."},
        {"numero": "6", "versos": "3:1-4:1",
         "milik": "]דתרתין ותלת שנין [ ] חזו לכן לדגלי",
         "analise": "[… עד]: até, restauração. דתרתין: ד, que, e תרתין, duas, feminino, concordando com שנין. ותלת: e três. שנין: anos. [יעברן]: passem, Peal imperfeito, restauração. חזו: vede. לכן: ל com sufixo de segunda pessoa plural, para vós, dativo de interesse. לדגלי: os sinais de.",
         "pt": "[... até] que dois e três anos [passem]. Vede para vós os sinais de",
         "conf": "[עד] ד: [até] que, o ד conservado. תרתין ותלת: dois e três, o e mantido (Milik traduz ou). שנין: anos. [יעברן]: [passem]. חזו: Vede. לכן: para vós, dativo, como em ii,14. לדגלי: os sinais de."},
        {"numero": "7", "versos": "4:1",
         "milik": "]ה ושלקה ואנתן טלל ומסתרין בעין מן קדמיה",
         "analise": "[קיטה די שמשה בהן כוי]ה: verão, em que o sol neles queima; restauração até o he final. ושלקה: ו e particípio feminino de שלק, escaldar, e escalda; {J:shelaq}. ואנתן: e vós. טלל: sombra, cobertura; {J:telal}. ומסתרין: ו e plural de מסתר, abrigo, esconderijo; {J:mistar}. בעין: Peal particípio plural de בעי, buscais. מן קדמיה: מן e קדם com sufixo de terceira pessoa, de diante dele (do sol).",
         "pt": "[verão, em que o sol neles queima] e escalda; e vós buscais sombra e abrigos de diante dele",
         "conf": "[…]ה: o he final do verbo restaurado com ele; [verão, em que o sol neles queima]. ושלקה: e escalda, o e mantido. ואנתן: e vós, o e mantido. טלל: sombra. ומסתרין: e abrigos, o e mantido. בעין: buscais, particípio, presente. מן קדמיה: de diante dele, o de de מן mantido."},
        {"numero": "8", "versos": "4:1",
         "milik": "ולמ]דרך על עפרה ו[ע]ל [כפ]יה לא תשכחון מן",
         "analise": "[על אנפי ארעא כויתה ולמ]: sobre a face da terra ardente, e a; restauração. דרך: com o ל restaurado, Peal infinitivo de דרך, pisar; {J:derakh}. על עפרה: sobre o pó. ו[ע]ל: e sobre; ע restaurado. [כפ]יה: as rochas, plural enfático de כף/כיפא; יה conservado; {J:kefa}. לא תשכחון: Peal imperfeito, segunda pessoa plural, de שכח, achar; com infinitivo, conseguir [?], N6; {J:shekhach}. מן: de, por causa de; o resto da frase está perdido.",
         "pt": "[sobre a face da terra ardente; e] pisar sobre o pó e [sobre] [as rochas] não conseguireis [?], por causa de",
         "conf": "ולמ]דרך: [e] pisar; o e e o ל restaurados, o verbo conservado. על עפרה: sobre o pó. ו[ע]ל: e [sobre], o e mantido. [כפ]יה: [as rochas]. לא תשכחון: não conseguireis, imperfeito, segunda pessoa plural (N6). מן: por causa de; ver N6."},
        {"numero": "9", "versos": "5:1",
         "milik": "א]ילניה כלהן יתניצ[ון] עליהן בהן ירוקין וחפין",
         "analise": "[… בכל א]ילניה: em todas as árvores; ילניה conservado. כלהן: todas elas. יתניצ[ון]: Ithpaal ou Ithpeel imperfeito, terceira pessoa plural, de נצץ, brotar, florescer; ון restaurado; {J:natsats}. עליהן: suas folhas, sujeito. בהן: nelas. ירוקין: verdes, plural; {J:yaroq}. וחפין: ו e Peal particípio plural de חפי, cobrir, e cobrindo; {J:chafa}.",
         "pt": "[... em todas] as árvores; todas elas: brotarão as suas folhas nelas, verdes e cobrindo",
         "conf": "[בכל א]ילניה: [em todas] as árvores. כלהן: todas elas. יתניצ[ון]: brotarão, imperfeito, terceira pessoa plural. עליהן: as suas folhas. בהן: nelas. ירוקין: verdes. וחפין: e cobrindo, o e mantido; particípio, sem objeto escrito."},
        {"numero": "10", "versos": "5:1",
         "milik": "לה]דר תשבחה [ ]ל[ו ו]אתבוננו בכל עבדיה אלין",
         "analise": "[… לה]דר: ל e הדר, esplendor, glória; דר conservado; {J:hadar}. תשבחה: louvor, com he final enfático ou de sufixo; {J:tishbacha}. [הל]ל[ו]: Pael imperativo plural de הלל, louvai; só um lamed conservado; restauração da edição, que Milik dá como conjectura (p. 149 / PDF 164). [ו]אתבוננו: e atentai. בכל: em todas. עבדיה: plural de עבד, obra, com he final: enfático plural do rolo (as obras) ou sufixo (suas obras), N2. אלין: estas.",
         "pt": "[... para o] esplendor do louvor. [Louvai] [e] atentai em todas estas obras.",
         "conf": "לה]דר: [para o] esplendor; o ל restaurado, a maior parte de הדר conservada. תשבחה: do louvor. [הל]ל[ו]: [Louvai]. [ו]אתבוננו: [e] atentai, o e restaurado entre colchetes. בכל: em todas, o em de ב mantido. עבדיה אלין: estas obras (N2)."},
        {"numero": "11", "versos": "5:1-2",
         "milik": "]הוא לעלם דעלמין עבד כל עבדיה אלין שנה",
         "analise": "[…]: lacuna; Milik restaura aqui o Deus que vive. הוא: ele. לעלם דעלמין: ל, עלם, eternidade, e ד com o plural עלמין, para a eternidade das eternidades; {J:alam}. עבד: Peal perfeito, terceira pessoa masculina singular, fez; sujeito הוא. כל עבדיה אלין: todas estas obras. שנה: ano; o que vinha depois (ano após ano, nas versões) está perdido.",
         "pt": "[...] ele, para a eternidade das eternidades, fez todas estas obras. Ano",
         "conf": "הוא: ele. לעלם דעלמין: para a eternidade das eternidades, as duas preposições ל e ד no português (para, das). עבד: fez, perfeito, terceira pessoa. כל עבדיה אלין: todas estas obras. שנה: Ano; a linha termina aí, e a lacuna é o começo da linha 12."},
        {"numero": "12", "versos": "5:2-4",
         "milik": "ו]כלהן עבדין ממרה ואנתן שניתן עבדכן",
         "analise": "[… ו]כלהן: e todas elas; o e restaurado. עבדין: Peal particípio plural de עבד, fazem. ממרה: nome ממר, palavra, ordem, com he final, sufixo de terceira pessoa (seu mandado) ou enfático; {J:memar}. ואנתן: e vós. שניתן: Pael perfeito, segunda pessoa masculina plural, de שני, mudastes. עבדכן: עבד com sufixo de segunda pessoa plural, sem iod de plural: a vossa obra.",
         "pt": "[... e] todas elas fazem o seu mandado. E vós mudastes a vossa obra,",
         "conf": "[ו]כלהן: [e] todas elas. עבדין: fazem, particípio, presente. ממרה: o seu mandado (N7). ואנתן: E vós, o e mantido. שניתן: mudastes, perfeito, segunda pessoa plural. עבדכן: a vossa obra, singular, como está escrito (N7)."},
        {"numero": "13", "versos": "5:4",
         "milik": "ותע]ברון עלוהי רברבן וקשין ביום טמתכן",
         "analise": "[… ותע]ברון: ו e Peal imperfeito, segunda pessoa masculina plural, de עבר; com על, transgredir contra; ברון conservado; {J:abar}. עלוהי: על com sufixo de terceira pessoa masculina sobre base plural, contra ele. רברבן: plural feminino de רברב, grandes; {J:ravrav}. וקשין: e duras, plural feminino de קשי; {J:qashe}. Os dois adjetivos sem nome valem por coisas, palavras. ביום (בפום): o rolo tem ביום, no dia; a Study Edition imprime ao lado a correção בפום, com a boca, e Milik também manda ler בפום (p. 146 / PDF 161, nota a), como as versões grega e etíope, N8. טמתכן: nome טמאה, impureza, com sufixo de segunda pessoa plural, escrito sem alef; {J:tumah}.",
         "pt": "[... e] transgredireis contra ele [coisas] grandes e duras no dia (com a boca) [?] da vossa impureza.",
         "conf": "[ותע]ברון: [e] transgredireis; o e restaurado, imperfeito, segunda pessoa plural. עלוהי: contra ele. רברבן וקשין: [coisas] grandes e duras, o e mantido; [coisas] acrescentado. ביום (בפום): no dia (com a boca) [?]; no dia é a palavra do rolo, e entre parênteses vem a correção da edição, como no aramaico, N8. טמתכן: da vossa impureza."},
        {"numero": "14", "versos": "5:4-5",
         "milik": "לב]בן לת שלם לכן אדין יומיכן תלוט[ון ו]שני",
         "analise": "[… לב]בן: corações, plural absoluto de לבב; לב restaurado, בן conservado. לת: לית escrito sem iod, não há; {J:lit}. שלם: paz. לכן: para vós. אדין: então. יומיכן: os vossos dias. תלוט[ון]: Peal imperfeito, segunda pessoa plural, de לוט, amaldiçoar; ון restaurado; {J:lut}. [ו]שני: e os anos de, construto; o e restaurado.",
         "pt": "[... corações]: não há paz para vós. Então amaldiçoareis os vossos dias, [e] os anos de",
         "conf": "[לב]בן: [corações], a maior parte restaurada. לת: não há. שלם: paz. לכן: para vós. אדין: Então. יומיכן: os vossos dias. תלוט[ון]: amaldiçoareis, imperfeito, segunda pessoa plural. [ו]שני: [e] os anos de, o e restaurado entre colchetes."},
        {"numero": "15", "versos": "5:5",
         "milik": "ושנ]י אבדנכן יסגין בל[וט ע]ל[מין ורח]מין",
         "analise": "[… ושנ]י: e os anos de; só o iod conservado. אבדנכן: nome אבדן, destruição, com sufixo de segunda pessoa plural; {J:avdan}. יסגין: Peal imperfeito, terceira pessoa plural, de סגי, ser muitos, multiplicar-se (família já consultada no glossário, Jastrow II p. 954-955 / PDF 271-272). בל[וט ע]ל[מין: ב, לוט, maldição, e עלמין, eternidades; restaurado em parte. [ורח]מין: e misericórdia, רחמין; מין conservado.",
         "pt": "[... e os anos] da vossa destruição se multiplicarão em [maldição de eternidades; e misericórdia]",
         "conf": "[ושנ]י: [e os anos de]. אבדנכן: da vossa destruição. יסגין: se multiplicarão, imperfeito, terceira pessoa plural. בל[וט ע]ל[מין: em [maldição de eternidades]; o em de ב conservado. [ורח]מין: [e misericórdia]."},
        {"numero": "16", "versos": "5:6",
         "milik": "שמהתכ]ן ללוט עלם ל[כל",
         "analise": "[… שמהתכ]ן: os vossos nomes; só o nun conservado. ללוט: ל e לוט, maldição, para maldição; {J:lut}. עלם: eternidade, absoluto. ל[כל: para todos; כל restaurado.",
         "pt": "[... os vossos nomes] para maldição de eternidade para [todos ...]",
         "conf": "[שמהתכ]ן: [os vossos nomes]. ללוט: para maldição. עלם: de eternidade. ל[כל: para [todos], o ל conservado."},
        {"numero": "17", "versos": "5:6",
         "milik": "]ולכל[",
         "analise": "ולכל: e para todos; o resto perdido.",
         "pt": "[...] e para todos [...]",
         "conf": "ולכל: e para todos, o e e o para mantidos."},
        {"numero": "18-27", "versos": "5:6 e seguintes",
         "milik": "] 18-27 [",
         "analise": "Intervalo de lacuna sem palavras. Um registro.",
         "pt": "[...]",
         "conf": "Lacuna. Um registro."},
    ],
    "notas": [
        ("N1", "ii,1-17",
         "Divisão em versos pelas marcas à margem de Milik (p. 340-341 / PDF 355-356): 2:2 começa depois de em sua ordem (linha 1); 2:3 em Vede os sinais (linha 2); 3:1 em Vede que todas (linha 4); 4:1 em Vede por vós (linha 6); 5:1 no início da linha 9; 5:2 em Ano (linha 11); 5:4 em E vós mudastes (linha 12); 5:5 em Então (linha 14); 5:6 na linha 16. O texto segue as linhas do rolo. Milik observa que a superfície da coluna está gasta e que várias leituras e restaurações são hipotéticas (p. 147 / PDF 162)."),
        ("N2", "ii,1; ii,10-11",
         "Neste rolo o he final serve a duas coisas: ao estado enfático (ארעה, a terra; מטרה, a chuva) e ao sufixo de terceira pessoa. Por isso בעבד‹ה› (ii,1) pode ser a obra ou a sua obra (a da terra), e עבדיה (ii,10-11) pode ser as obras ou as suas obras. Em ii,1 o português dá na sua obra, porque o he foi acrescentado acima da linha pelo copista, o que favorece um sufixo; Milik traduz its works. Em ii,10-11 עבדיה vem com o demonstrativo אלין, estas, e o português dá estas obras; a leitura suas obras fica nesta nota. O ל de לארעה (ii,1) só marca o objeto de vede. בסרכן: o sufixo de terceira pessoa plural neste rolo é -הן (כלהן ii,4; דעליהן ii,5; עליהן ii,9); aqui está só -ן, sem he; em sua ordem segue a leitura das duas edições (Study Edition p. 401 / PDF 426; Milik p. 146 / PDF 161). אתבוננו, Ithpolel de בין: o Jastrow não tem Ithpolel aramaico; dá ao Ithpeel aramaico refletir sobre, compreender, e ao Hitpolel hebraico ter cuidado, refletir; {J:bin}; atentai em guarda o ב do aramaico. סרך: o Jastrow não registra o sentido ordem (dá entrelaçar, agarrar-se, e סרכא, adesão; {J:serakh}); ordem, maneira, é o sentido do hebraico de Qumran, no título Serekh haYachad do glossário (Klein p. 459 / PDF 475, consulta de 1QS); o português segue esse sentido, que o contexto (os astros não transgridem) pede. עבר no Afel, {J:abar}."),
        ("N3", "ii,2-3; ii,6",
         "דגל: o Jastrow dá tropa, divisão, coorte e estandarte, bandeira; {J:degel}. Sinais estende o sentido de estandarte, marca visível, e é o que o contexto pede (o inglês da edição também diz sinais). Milik entende os sinais como os fenômenos naturais regulares e cíclicos (p. 147-148 / PDF 162-163). A forma דגלי é construto plural: sinais do verão (restaurado) e sinais do inverno. Fica sinais, distinto de נחש, presságios, na coluna iv. דמ[נ]ד[עם לא ל]אשניה (ii,2): ל com infinitivo Afel depois de não; o português que não há coisa alguma a mudar acrescenta há dentro do colchete da restauração. מנדעם, {J:mindaam}; שני, {J:shena}. מתחזא, {J:chaza}. Em ii,3, antes de עליה, a edição imprime letras ilegíveis; Milik (p. 148 / PDF 163) sugere que ali estava o orvalho, e que o copista omitiu um imperativo antes de ובדגלי; nada disso foi acrescentado. שתוא: inverno; o Jastrow registra a palavra com samekh, סתו, סתוא, e não com shin; {J:sitwa}."),
        ("N4", "ii,4-5",
         "עננה é singular enfático, a nuvem, sujeito coletivo do plural שפכין, derramam; Milik registra a concordância (p. 148 / PDF 163). O português dá as nuvens para a frase concordar; o singular aramaico fica nesta nota. ענן, {J:anan}; שפך, {J:shefakh}. מיבישין: particípio de tema derivado de יבש, {J:yevesh}; estão secas traduz o particípio (estado); secam, ao modo de processo, é a outra leitura. Em ii,5, דעליהן foi lido ד + עליהן, cujas folhas, e não sobre elas, porque מתקימין pede um sujeito; עלה, {J:aleh}. מתקימי‹ן›: o nun final foi escrito acima da linha pelo copista (Study Edition PDF 425; Milik p. 340 / PDF 355); קום Ithpaal, {J:qum}. As catorze árvores de folhas perenes são assunto do comentário de Milik (p. 148 / PDF 163), que não entra no texto. Na extração da fonte, esse nun tinha ido para a linha 6; foi recolocado pela imagem."),
        ("N5", "ii,6-7",
         "דתרתין ותלת שנין: dois e três anos; Milik e as versões dizem dois ou três. O português mantém o e do original, que 4Q204 também tem (N11). As palavras do sol em ii,7 estão quase todas na restauração da edição; conservados: o he final do verbo (queima), ושלקה, ואנתן טלל ומסתרין בעין מן קדמיה. שלק, {J:shelaq}; טלל, {J:telal}; מסתר, {J:mistar}. מן קדמיה: de diante dele, isto é, do sol, como lê Milik. Na linha 2 a mesma grafia קדמיה está na restauração, com o sentido o primeiro; são palavras diferentes que se escrevem igual."),
        ("N6", "ii,8",
         "לא תשכחון: imperfeito de שכח, achar; {J:shekhach}. O Jastrow registra só achar e, no Ithpeel, ser achado; não registra poder. Com infinitivo, achar a pisar, o português dá não conseguireis, e marca [?]; o inglês da edição põe sem achar um modo de andar, que é a leitura literal. O infinitivo restaurado ולמדרך, pisar, {J:derakh}, é o complemento. כפיה: as rochas, {J:kefa}. מן no fim da linha é de, por causa de; o que vinha depois (o calor, na restauração de Milik) está perdido; o português escreve por causa de, sentido do מן aqui, sem acrescentar o objeto."),
        ("N7", "ii,9-12",
         "יתניצון: imperfeito de tema derivado de נצץ, {J:natsats}; brotarão mantém o imperfeito, cujo valor de tempo na descrição da natureza é contextual (presente habitual nas traduções). ירוק, {J:yaroq}; חפי, {J:chafa}; וחפין, e cobrindo, fica sem objeto, como no aramaico; Milik acrescenta as árvores na restauração. הדר, {J:hadar}; תשבחה, {J:tishbacha}. לעלם דעלמין: para a eternidade das eternidades, {J:alam}; o glossário registra עלמא como eternidade [?] e mundo em 1QapGen; aqui o par singular e plural decide eternidade. ממרה (ii,12): ממר, {J:memar}; o português usa mandado, para distinguir de מלה, palavra (i,3); fazer o seu mandado é obedecer. עבדכן: sem iod de plural, a vossa obra; Milik traduz your works. Milik nota que o rolo põe perfeito em mudastes e imperfeitos depois (p. 149 / PDF 164); o português segue as formas."),
        ("N8", "ii,13",
         "ביום (בפום): o copista escreveu ביום, no dia. A Study Edition imprime entre parênteses a leitura corrigida בפום, com a boca (sinal da edição para correção do editor, Introdução, PDF 12), e Milik manda ler o mesmo (p. 146 / PDF 161, nota a). As versões têm boca. O português espelha a linha da edição: no dia, a palavra do rolo, e entre parênteses com a boca, a correção; marca [?] porque as duas dão sentido (no dia da vossa impureza; com a boca da vossa impureza). O mesmo sinal de parênteses vale para o acréscimo (עסר) em iii,12. עבר על, transgredir contra, {J:abar}; רברב, {J:ravrav}; קשי, {J:qashe}; [coisas] foi acrescentado porque os adjetivos estão sem nome. טמאה, {J:tumah}; a forma טמתכן não tem alef."),
        ("N9", "ii,14-17",
         "לת: לית sem iod, não há, {J:lit}. לוט, amaldiçoar e maldição, {J:lut}. אבדן, destruição, {J:avdan}. יסגין: סגי, já registrado no glossário (Jastrow II p. 954-955 / PDF 271-272), consulta anterior. A maior parte de ii,14-16 está restaurada pelas versões; o português traduz só o que a edição imprime, entre colchetes."),
        ("N10", "ii,1-27",
         "Texto-base: Study Edition p. 400 / PDF 425, imagem aberta e ampliada. Conferência do conservado: Milik, transcrição diplomática p. 340-341 / PDF 355-356, imagens ampliadas; comentário p. 145-149 / PDF 160-164, camada de texto lida. As leituras de Milik coincidem com as da Study Edition nas letras conservadas desta coluna, com uma exceção: em ii,3, entre as letras ilegíveis antes de עליה, Milik imprime um iod (p. 340 / PDF 355), que a Study Edition não imprime. Comparação posterior com o inglês da Study Edition (p. 401 / PDF 426): ver a conferência."),
    ],
    "termos": [
        "דגל / דגלא: sinais (fenômenos regulares), distinto de נחש, presságios.",
        "ממר: mandado, distinto de מלה, palavra.",
        "עבד (nome): obra.",
        "עבר: transgredir (Afel; Peal com על).",
        "לעלם דעלמין: para a eternidade das eternidades.",
    ],
    "consultas": [
        ("abar", "ii,1; ii,13"), ("serakh", "ii,1"), ("bin", "ii,1; ii,10"), ("obad", "ii,1; ii,10-12"),
        ("acharan", "ii,2"), ("mindaam", "ii,2"), ("shena", "ii,2; ii,12"), ("chaza", "ii,2"),
        ("degel", "ii,2.3.6"), ("sitwa", "ii,3"), ("anan", "ii,4"), ("shefakh", "ii,4"),
        ("yevesh", "ii,4"), ("aleh", "ii,5.9"), ("qum", "ii,5"), ("shelaq", "ii,7"),
        ("telal", "ii,7"), ("mistar", "ii,7"), ("derakh", "ii,8"), ("kefa", "ii,8"), ("shekhach", "ii,8"),
        ("natsats", "ii,9"), ("yaroq", "ii,9"), ("chafa", "ii,9"), ("hadar", "ii,10"), ("tishbacha", "ii,10"),
        ("alam", "ii,11.15-16"), ("memar", "ii,12"), ("ravrav", "ii,13"), ("qashe", "ii,13"), ("tumah", "ii,13"),
        ("lit", "ii,14"), ("lut", "ii,14-16"), ("avdan", "ii,15"),
    ],
    "consultas_fim": "Não consultados nesta unidade, por não haver hesitação: ולא, não; ארע, terra; כל, todo; מטר, chuva (consultado na coluna iii como parte de nome); בעי, buscar; עפר, pó; שנה, ano; שלם, paz; יום, dia; פום, boca; רחמין, misericórdia (restaurado). סגי por consulta anterior (glossário, 1QapGen XIII,14). Milik, The Books of Enoch: p. 340-341 / PDF 355-356, transcrição diplomática; p. 145-149 / PDF 160-164, reconstrução, tradução e comentário. As leituras dele entram só em nota. Study Edition, Introdução, PDF 12: sinais da edição (colchetes, chaves, parênteses, letras acima da linha).",
    "conf_final": "Resultado: dezessete linhas com palavras e um intervalo; nenhuma palavra conservada pulada, nenhum acréscimo fora de colchetes, nenhuma linha fundida. Acréscimos: há (ii,2, dentro da restauração), [coisas] (ii,13). Comparação com o inglês da Study Edition depois desta releitura: feita com o inglês da Study Edition (p. 401 / PDF 426). Nenhuma palavra conservada sem correspondente e nenhum acréscimo fora de colchetes. Ajuste feito: ii,1, sua passou a ‹sua›, porque o he do sufixo está acima da linha. Diferenças de interpretação mantidas: ii,6 דתרתין ותלת, o inglês dá dois ou três, o português mantém o e do aramaico; ii,7 ושלקה, o inglês dá aquece, o português escalda, mais perto de שלק, ferver; ii,13 ותע]ברון, o inglês dá um passado, o português mantém o imperfeito, transgredireis; ii,13 a correção בפום, boca, é lida pelas duas traduções..",
}

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from col_iii import COL as _III
from col_iv_vi import COL_IV as _IV, COL_V as _V, COL_VI as _VI
COLUNAS["iii"] = _III
COLUNAS["iv"] = _IV
COLUNAS["v"] = _V
COLUNAS["vi"] = _VI
from variantes import aplicar as _aplicar_variantes
_aplicar_variantes(COLUNAS)

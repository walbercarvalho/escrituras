# Trocas de letra conferidas na imagem de Dillmann que entram no texto de trabalho (F37).
# Fonte: diferencas/registro.json (etapa 4): aplica "LET" (85) e "nenhuma das duas" (1, D32);
# "HaCohen" e "dúvida" ficam como HaCohen. Mais EXTRA: erros comuns a HaCohen e LET achados na etapa 4.
# Os arquivos de 01-fontes não mudam; a troca é feita só no texto que vai para fonte/.
import os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(AQUI, "..", "diferencas", "registro.json")
APLICA = ("LET", "nenhuma das duas")
# (capítulo, forma recebida, forma de trabalho, id, motivo)
EXTRA = [(40, "ርኢኢኩ", "ርኢኩ", "X01",
          "40:2: HaCohen e LET têm ርኢኢኩ; a impressão (PDF 28) e o aparato trazem ርኢኩ (etapa 4, registro.md)"),
         (1, "ወይትዋቀስ ፡ ኵሎ ፡ ዘሥጋ", "ወይትዋቀስ ፡ ኵሉ ፡ ዘሥጋ", "X02",
          "1:9: HaCohen e LET têm ኵሎ; a impressão (PDF 7) traz ኵሉ (etapa 5, cap01/retificacoes-transcricao.json)"),
         (3, "ዐፀው ፡ እፎ", "ዕፀው ፡ እፎ", "X03",
          "3:1: HaCohen tem ዐፀው; a impressão (PDF 8) traz ዕፀው (etapa 7, cap03/retificacoes-transcricao.json)"),
         (3, "፬ዐፀው", "፬ዕፀው", "X04",
          "3:1: HaCohen tem ዐፀው; a impressão (PDF 8) traz ዕፀው (etapa 7, cap03/retificacoes-transcricao.json)"),
         (4, "ላእሌሃ", "ላዕሌሃ", "X05",
          "4:1: HaCohen tem ላእሌሃ; a impressão (PDF 8) traz ላዕሌሃ (etapa 7, cap04/retificacoes-transcricao.json)"),
         (4, "ዋእያ", "ዋዕያ", "X06",
          "4:1: HaCohen tem ዋእያ; a impressão (PDF 8) traz ዋዕያ (etapa 7, cap04/retificacoes-transcricao.json)"),
         (5, "እላ ፡ ተዐደውክሙ", "አላ ፡ ተዐደውክሙ", "X07",
          "5:4: HaCohen tem እላ; a impressão (PDF 8) traz አላ (etapa 7, cap05/retificacoes-transcricao.json)"),
         (5, "ላዐለ", "ላዕለ", "X08",
          "5:4: HaCohen tem ላዐለ; a impressão (PDF 8) traz ላዕለ (etapa 7, cap05/retificacoes-transcricao.json)"),
         (5, "ኵሎ ፡ መዋእለ", "ኵሎ ፡ መዋዕለ", "X09",
          "5:9: HaCohen tem መዋእለ; a impressão (PDF 9) traz መዋዕለ (etapa 7, cap05/retificacoes-transcricao.json)"),
         (5, "ኵሉ ፡ መዋእለ", "ኵሉ ፡ መዋዕለ", "X10",
          "5:9: HaCohen tem መዋእለ; a impressão (PDF 9) traz መዋዕለ (etapa 7, cap05/retificacoes-transcricao.json)"),
         (6, "መዋእል", "መዋዕል", "X11",
          "6:1: HaCohen tem መዋእል; a impressão (PDF 9) traz መዋዕል (etapa 7, cap06/retificacoes-transcricao.json)"),
         (3, "ዘኢይትነገፍኡ", "ዘኢይትነገፉ", "X12",
          "3:1: HaCohen tem ዘኢይትነገፍኡ; a impressão (PDF 8) traz uma só letra, ፉ (etapa 7, leitor independente, cap03/retificacoes-transcricao.json)"),
         (5, "ይትክደኑ", "ይትከደኑ", "X13",
          "5:1: HaCohen tem ይትክደኑ; a impressão (PDF 8) traz ከ (etapa 7, leitor independente, cap05/retificacoes-transcricao.json)"),
         (6, "አኪበኤል", "አኪቤኤል", "X14",
          "6:7: HaCohen tem አኪበኤል; a impressão (PDF 9) traz ቤ (etapa 7, leitor independente, cap06/retificacoes-transcricao.json)"),
         (7, "ረዓይተ ፡ ዐበይተ", "ረዓይተ ፡ ዐቢይተ", "X15",
          "7:2: HaCohen tem ዐበይተ; a impressão (PDF 10) traz ዐቢይተ (etapa 7, cap07/retificacoes-transcricao.json)"),
         (8, "ፈትሐ ፡ ስብዓታተ", "ፈትሐ ፡ ስብዐታተ", "X16",
          "8:3: HaCohen tem ስብዓታተ; a impressão (PDF 10) traz ስብዐታተ (etapa 7, cap08/retificacoes-transcricao.json)"),
         (9, "ወኵሎ ፡ ዓመፃ ፡ ዘይትገበር", "ወኵሎ ፡ ዐመፃ ፡ ዘይትገበር", "X17",
          "9:1: HaCohen tem ዓመፃ; a impressão (PDF 10) traz ዐመፃ (etapa 7, cap09/retificacoes-transcricao.json)"),
         (9, "ስብሐቲከ ፡ ውስተ ፡ ኵሎ", "ስብሐቲከ ፡ ውስተ ፡ ኵሉ", "X18",
          "9:4: HaCohen tem ኵሎ; a impressão (PDF 10) traz ኵሉ (etapa 7, cap09/retificacoes-transcricao.json)"),
         (9, "መሀረ ፡ ኵሎ ፡ ዓመፃ", "መሀረ ፡ ኵሎ ፡ ዐመፃ", "X19",
          "9:6: HaCohen tem ዓመፃ; a impressão (PDF 11) traz ዐመፃ (etapa 7, cap09/retificacoes-transcricao.json)"),
         (10, "ኵሎ ፡ ኀጢአተ", "ኵሎ ፡ ኃጢአተ", "X20",
          "10:8: HaCohen tem ኀጢአተ; a impressão (PDF 11) traz ኃጢአተ (etapa 7, cap10/retificacoes-transcricao.json)"),
         (10, "ወኵሎ ፡ ዕፀወ", "ወኵሉ ፡ ዕፀወ", "X21",
          "10:19: HaCohen tem ወኵሎ; a impressão (PDF 12) traz ወኵሉ (etapa 7, cap10/retificacoes-transcricao.json)"),
         (10, "መስፈርተ ፡ ኤልያስ", "መስፈርት ፡ ኤልያስ", "X22",
          "10:19: HaCohen tem መስፈርተ; a impressão (PDF 12) traz መስፈርት (etapa 7, cap10/retificacoes-transcricao.json)"),
         (10, "እምኵሉ ፡ ኀጢአት", "እምኵሉ ፡ ኃጢአት", "X23",
          "10:20: HaCohen tem ኀጢአት; a impressão (PDF 12) traz ኃጢአት (etapa 7, cap10/retificacoes-transcricao.json)"),
         (11, "ወርትዐ", "ወርትዕ", "X24",
          "11:2: HaCohen tem ወርትዐ; a impressão (PDF 13) traz ወርትዕ (etapa 7, cap11/retificacoes-transcricao.json)"),
         (8, "ርስዐት ፡ ዓቢይ", "ርስዐት ፡ ዐቢይ", "X25",
          "8:2: HaCohen tem ዓቢይ; a impressão (PDF 10) traz ዐቢይ, sem perna; apontada pelo leitor independente (etapa 7, cap08/retificacoes-transcricao.json)"),
         (12, "ወኅድገተ ፡ ኀጢአት", "ወኅድገተ ፡ ኃጢአት", "X26",
          "12:5: HaCohen tem ኀጢአት; a impressão (PDF 13) traz ኃጢአት (etapa 7, cap12/retificacoes-transcricao.json)"),
         (13, "ወግፍዕ ፤ ወኀጢአት", "ወግፍዕ ፤ ወኃጢአት", "X27",
          "13:2: HaCohen tem ወኀጢአት; a impressão (PDF 13) traz ወኃጢአት (etapa 7, cap13/retificacoes-transcricao.json)"),
         (14, "ላዐለ", "ላዕለ", "X28",
          "14:9: HaCohen tem ላዐለ; a impressão (PDF 15) traz ላዕለ (etapa 7, cap14/retificacoes-transcricao.json)"),
         (14, "ቤት ፡ ዓቢይ", "ቤት ፡ ዐቢይ", "X29",
          "14:10: HaCohen tem ዓቢይ; a impressão (PDF 15) traz ዐቢይ (etapa 7, cap14/retificacoes-transcricao.json)"),
         (14, "ወበእንተ ፡ ዐበዩ", "ወበእንተ ፡ ዕበዩ", "X30",
          "14:16: HaCohen tem ዐበዩ; a impressão (PDF 15) traz ዕበዩ (etapa 7, cap14/retificacoes-transcricao.json)"),
         (16, "ያበዝኃ", "ያበዝኁ", "X31",
          "16:3: HaCohen tem ያበዝኃ; a impressão (PDF 17) traz ያበዝኁ (etapa 7, cap16/retificacoes-transcricao.json)"),
         (14, "ይራደፍድ", "ይፈደፍድ", "X32",
          "14:16: HaCohen tem ይራደፍድ; a impressão (PDF 15) traz ይፈደፍድ (etapa 7, cap14/retificacoes-transcricao.json)"),
         (14, "እርዕዱ", "እርዕድ", "X33",
          "14:24: HaCohen tem እርዕዱ; a impressão (PDF 16) traz እርዕድ (etapa 7, leitor independente, cap14/retificacoes-transcricao.json)"),
         (15, "ውሉዱ", "ውሉድ", "X34",
          "15:5: HaCohen tem ውሉዱ; a impressão (PDF 16) traz ውሉድ (etapa 7, leitor independente, cap15/retificacoes-transcricao.json)"),
         (14, "በይእቲ ፡ ራእይ ፡", "በይእቲ ፡ ራእይ ።", "X35",
          "14:1: HaCohen tem ፡ depois de ራእይ; a impressão (PDF 14) traz ። (etapa 7, leitor independente, cap14/retificacoes-transcricao.json)"),
         (18, "ዘእ ፡ ሳት", "ዘእሳት", "X36",
          "18:11: HaCohen separa a palavra com ፡; a impressão (PDF 18) traz ዘእሳት inteira (etapa 7, cap18/retificacoes-transcricao.json)"),
         (19, "መላ ፡ እክት", "መላእክት", "X37",
          "19:1: HaCohen separa a palavra com ፡ na quebra de linha; a impressão (PDF 19) traz መላእክት sem separador (etapa 7, cap19/retificacoes-transcricao.json)"),
         (20, "አስማ ፡ ቲሆሙ", "አስማቲሆሙ", "X38",
          "20:1: HaCohen separa a palavra com ፡; a impressão (PDF 19) traz አስማቲሆሙ sem separador (etapa 7, cap20/retificacoes-transcricao.json)"),
         (21, "ኅብረ", "ኅቡረ", "X39",
          "21:3: HaCohen tem ኅብረ; a impressão (PDF 19) traz ኅቡረ, partida na quebra de linha (etapa 7, cap21/retificacoes-transcricao.json)"),
         (21, "ወግፉም", "ወግሩም", "X40",
          "21:2: HaCohen tem ወግፉም; a impressão (PDF 19) traz ወግሩም (etapa 7, cap21/retificacoes-transcricao.json)"),
         (22, "ጊ ፡ ዜ", "ጊዜ", "X41",
          "22:3: HaCohen separa a palavra com ፡; a impressão (PDF 20) traz ጊዜ sem separador (etapa 7, cap22/retificacoes-transcricao.json)"),
         (24, "ወስብሕ", "ወስቡሕ", "X42",
          "24:2: HaCohen tem ወስብሕ; a impressão (PDF 21) traz ወስቡሕ, com o ቡ de ክቡር da mesma linha (etapa 7, cap24/retificacoes-transcricao.json)"),
         (26, "አዕፅቅ", "አዕፁቅ", "X43",
          "26:1: HaCohen tem አዕፅቅ; a impressão (PDF 23) traz አዕፁቅ, com o ፁ de ወዕፁ de 24:4 (etapa 7, cap26/retificacoes-transcricao.json)"),
         (26, "ማይ ፡ መንገለ ፡ ደብር ፡", "ማይ ፡ መንገለ ፡ ደብር ።", "X44",
          "26:3: HaCohen tem ፡ no fim do versículo; a impressão (PDF 23) traz ። (etapa 7, cap26/retificacoes-transcricao.json)"),
         (30, "ከመ ፡ ዘኢይትዌዳዕ ፡", "ከመ ፡ ዘኢይትዌዳዕ ።", "X45",
          "30:1: HaCohen tem ፡ no fim do versículo; a impressão (PDF 24) traz ። (etapa 7, cap30/retificacoes-transcricao.json)"),
         (32, "አድባ ፡ ር", "አድባር", "X46",
          "32:2: HaCohen separa a palavra com ፡; a impressão (PDF 24) traz አድባር sem separador (etapa 7, cap32/retificacoes-transcricao.json)"),
         (36, "በበ ፡ ፩እምእልኩ", "በበ፩ ፡ እምእልኩ", "X47",
          "36:3: HaCohen põe ፡ antes do numeral; a impressão (PDF 25) traz በበ ፩ ፡ እምእልኩ, com o separador depois de ፩, e o lema do aparato é በበ፩ (etapa 7, leitor independente; cap36/retificacoes-transcricao.json)"),
         (37, "ይኀይስ", "ይኄይስ", "X48",
          "37:3: HaCohen tem ይኀይስ; a impressão (PDF 26) traz o ኄ de quinta ordem, com o anel; o lema do aparato (A ይኄይሱ) tem a mesma ordem (etapa 8, cap37/retificacoes-transcricao.json)"),
         (38, "በኀጢአቶሙ", "በኃጢአቶሙ", "X49",
          "38:1: HaCohen tem በኀጢአቶሙ; a impressão (PDF 26) traz ኃ de quarta ordem, com a perna de ኃጥኣን da mesma linha (etapa 8, cap38/retificacoes-transcricao.json)"),
         (39, "አቦ ፡ ማኅለቅት", "አልቦ ፡ ማኅለቅት", "X50",
          "39:11: HaCohen tem አቦ; a impressão (PDF 28) traz አልቦ (etapa 8, cap39/retificacoes-transcricao.json)"),
         (41, "ኅብኣቲሆሙ", "ኅቡኣቲሆሙ", "X51",
          "41:1: HaCohen tem ኅብኣቲሆሙ; a impressão (PDF 29) traz ኅቡኣቲሆሙ, como ኅቡአተ de 41:3 (etapa 8, cap41/retificacoes-transcricao.json)"),
         (41, "ስብሕ", "ስቡሕ", "X52",
          "41:5: HaCohen tem ስብሕ; a impressão (PDF 29) traz ስቡሕ, como X42 (etapa 8, cap41/retificacoes-transcricao.json)"),
         (39, "ወ፩ ፡ ይከውን", "ወ፩ይከውን", "X53",
          "39:1: HaCohen põe ፡ depois do numeral; a impressão (PDF 27) traz ወ ፩ ይከውን sem separador (etapa 8, cap39/retificacoes-transcricao.json)"),
         (41, "፩ ፡ ምስለ", "፩ምስለ", "X54",
          "41:5: HaCohen põe ፡ depois do numeral; a impressão (PDF 29) traz ፩ ምስለ sem separador (etapa 8, cap41/retificacoes-transcricao.json)"),
         (41, "፩ ፡ ለካልኡ", "፩ለካልኡ", "X55",
          "41:7: HaCohen põe ፡ depois do numeral; a impressão (PDF 29) traz ፩ ለካልኡ sem separador, e o lema do aparato é ፩ለካልኡ (etapa 8, cap41/retificacoes-transcricao.json)"),
         (41, "ምድር ፡ የኅድር", "ምድር ፡ የኀድር", "X56",
          "41:4: HaCohen tem የኅድር; a impressão (PDF 29, linha 18 do corpo) traz የኀድር, de primeira ordem, como o lema de D (የኀድሩ); achado do leitor independente (etapa 8, cap41/retificacoes-transcricao.json)"),
         (45, "ከመዝ ፡ ይትዐቀብ ፡", "ከመዝ ፡ ይትዐቀቡ ፡", "X57",
          "45:2: HaCohen tem ይትዐቀብ; a impressão (PDF 30, linha 30 do corpo, a 8x) traz ይትዐቀቡ, plural depois de እለ (etapa 8, cap45/retificacoes-transcricao.json)"),
         (50, "መዋዕ ፡ ዲቤሆሙ", "መዋዕል ፡ ዲቤሆሙ", "X58",
          "50:1: HaCohen tem መዋዕ, sem a última letra; a impressão (PDF 33, linha 32 do corpo) traz መዋዕል (etapa 8, cap50/retificacoes-transcricao.json)"),
         (51, "ያንፈርዕፅ", "ያንፈርዕፁ", "X59",
          "51:4: HaCohen tem ያንፈርዕፅ; a impressão (PDF 34, linha 17 do corpo, a 8x) traz ያንፈርዕፁ, plural com sujeito plural (etapa 8, cap51/retificacoes-transcricao.json)"),
         (43, "የኅድሩ ፡ ዲበ ፡ የብስ", "የኀድሩ ፡ ዲበ ፡ የብስ", "X60",
          "43:4: HaCohen tem የኅድሩ; a impressão (PDF 30, linha 20 do corpo, a 7x) traz የኀድሩ, com ኀ de primeira ordem, como em 41:4 (etapa 8, leitor independente, cap43/retificacoes-transcricao.json)"),
         (53, "ለመአከ ፡ ሰላም", "ለመልአከ ፡ ሰላም", "X61",
          "53:4: HaCohen tem ለመአከ; a impressão (PDF 35, linha 22 do corpo) traz ለመልአከ (etapa 8, cap53/retificacoes-transcricao.json)"),
         (53, "እም ፡ ጻማ", "እምጻማ", "X62",
          "53:7: HaCohen tem እም ፡ ጻማ; a impressão (PDF 35, linha 29 do corpo) traz እምጻማ (etapa 8, cap53/retificacoes-transcricao.json)"),
         (54, "እንዘ ፡ እብ ፡ እሉ", "እንዘ ፡ እብል ፡ እሉ", "X63",
          "54:4: HaCohen tem እብ; a impressão (PDF 36, linha 3 do corpo) traz እብል (etapa 8, cap54/retificacoes-transcricao.json)"),
         (56, "የሐውፉ", "የሐውሩ", "X64",
          "56:2: HaCohen tem የሐውፉ; a impressão (PDF 37, linha 7 do corpo) traz የሐውሩ (etapa 8, cap56/retificacoes-transcricao.json)"),
         (56, "፩፩ ፡ ለኅሩያነ", "፩፩ለኅሩያነ", "X65",
          "56:3: HaCohen tem ፩፩ ፡ ለኅሩያነ; a impressão (PDF 37, linha 8 do corpo) traz ፩፩ለኅሩያነ (etapa 8, cap56/retificacoes-transcricao.json)"),
         (56, "ሲኦ ፡ ል", "ሲኦል", "X66",
          "56:8: HaCohen tem ሲኦ ፡ ል; a impressão (PDF 37, linha 25 do corpo) traz ሲኦል (etapa 8, cap56/retificacoes-transcricao.json)"),
         (58, "ስብሕ ፡ ክፍልክሙ", "ስቡሕ ፡ ክፍልክሙ", "X67",
          "58:2: HaCohen tem ስብሕ; a impressão (PDF 38, linha 6 do corpo) traz ስቡሕ (etapa 8, cap58/retificacoes-transcricao.json)"),
         (58, "ወይረክብ", "ወይረክቡ", "X68",
          "58:4: HaCohen tem ወይረክብ; a impressão (PDF 38, linha 9 do corpo) traz ወይረክቡ (etapa 8, cap58/retificacoes-transcricao.json)"),
         (60, "፭፻ ፡ ወበወርኅ", "፭፻ወበወርኅ", "X69",
          "60:1: HaCohen tem ፭፻ ፡ ወበወርኅ; a impressão (PDF 38, linha 28 do corpo) não tem separador depois do numeral (etapa 8, cap60/retificacoes-transcricao.json)"),
         (60, "ለዑል", "ለልዑል", "X70",
          "60:1: HaCohen tem ለዑል; a impressão (PDF 38, linha 31 do corpo) traz ለልዑል (etapa 8, cap60/retificacoes-transcricao.json)"),
         (60, "ኅብር", "ኅቡር", "X71",
          "60:20: HaCohen tem ኅብር; a impressão (PDF 40, linha 25 do corpo) traz ኅቡር (etapa 8, cap60/retificacoes-transcricao.json)"),
         (61, "ሖፉ", "ሖሩ", "X72",
          "61:2: HaCohen tem ሖፉ; a impressão (PDF 41, linha 12 do corpo) traz ሖሩ (etapa 8, cap61/retificacoes-transcricao.json)"),
         (61, "ወይጠበብ", "ወይጠበቡ", "X73",
          "61:7: HaCohen tem ወይጠበብ; a impressão (PDF 41, linha 25 do corpo) traz ወይጠበቡ (etapa 8, cap61/retificacoes-transcricao.json)"),
         (61, "ኪሩቤ ፡ ወሱራፌል", "ኪሩቤል ፡ ወሱራፌል", "X74",
          "61:10: HaCohen tem ኪሩቤ; a impressão (PDF 42, linha 2 do corpo) traz ኪሩቤል (etapa 8, cap61/retificacoes-transcricao.json)")]

def trocas(cap, t):
    """Lista de (ini, fim, forma_trabalho, id) no texto t de HaCohen do capítulo, em ordem."""
    out = []
    for x in json.load(open(REG, encoding="utf-8")):
        if x["cap"] != cap or x["decide"] not in APLICA:
            continue
        assert t[x["hc_ini"]:x["hc_fim"]] == x["hacohen"], (x["id"], t[x["hc_ini"]:x["hc_fim"]])
        out.append((x["hc_ini"], x["hc_fim"], x["forma_trabalho"], x["id"]))
    for c, rec, trab, i, _ in EXTRA:
        if c == cap:
            assert t.count(rec) == 1, (i, t.count(rec))
            a = t.index(rec)
            out.append((a, a + len(rec), trab, i))
    return sorted(out)

def aplicar(t, ts, a=0, b=None):
    """Aplica ao trecho t[a:b] as trocas com a <= ini < b (inserção no início do trecho entra nele)."""
    b = len(t) if b is None else b
    s, pos, usadas = [], a, []
    for ini, fim, nova, i in ts:
        if a <= ini < b or (ini == fim == b == len(t)):
            assert fim <= b, (i, "troca atravessa o corte")
            s.append(t[pos:ini] + nova)
            pos = fim
            usadas.append(i)
    s.append(t[pos:b])
    return "".join(s), usadas

"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 6 a 15."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("ክልኤ ፡ ዕፅፈት: dupla [?], 6:21, família ʿṣf, p.75/PDF127, cabeçalho do verbete não visto.",
  "ክልኤ ፡ ዕፅፈት: dupla, 6:21; Leslau ʿaṣafa p.74/PDF126: kəlʾe ʿəṣufāt, twofold (marca retirada na revisão F49)."),
 ("ምዕራፍ: estádio [?], 10:20-21.", "ምዕራፍ: estádio, 10:21 (Leslau maʿarāf p.69/PDF121, medida de comprimento; marca retirada na revisão F49)."),
 ("- ድርስ: carvalho [?], 13:1 e 13:6, p.144/PDF196; ባላን: balan [?], transliterado, p.96/PDF148.",
  "- ድርስ: carvalho, 13:1 e 13:6, p.144/PDF196 (em 13:6 está ao lado das oliveiras, o que exclui olive tree); ባላን: balan, transliterado, p.96/PDF148, para não se confundir com ድርስ no mesmo versículo (marcas retiradas na revisão F49)."),
 ("- ጠሌ, 14:9: cabra [?];", "- ጠሌ, 14:9: cabra, nome comum da espécie (marca retirada na revisão F49);"),
 ("- ምክሳብ: prepúcio [?], 15:23,", "- ምክሳብ: prepúcio, 15:23 (Leslau maksab p.295/PDF347, foreskin; marca retirada na revisão F49),"),
 ("o glossário tem ድርስ, carvalho [?], em 13:1.", "o glossário tem ድርስ, carvalho, em 13:1."),
 ("ኰነነ como dominar em 1:19-20, 12:20 e 19:28;",
  "ኰነነ como dominar em 1:19-20 e 12:29 (corrigido na revisão de 6-15: 12:20 tem ይሴለጡ e 19:28 tem ይመብሉ, de መበለ, outras raízes);"),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão dos lotes 6-10 e 11-15, 09/12/2026 (F49, frentes A e C)

Formas fixadas ou corrigidas na releitura dos capítulos 6 a 15 contra o impresso; páginas do Leslau abertas em imagem nesta revisão.

- ውስተ: em, também em 6:7 (em vossas almas[?], antes por vossas almas, que seguia Gênesis 9:5); Leslau wəsta p.620/PDF672 não dá por.
- ሐዲስ: novo, adjetivo (Leslau ḥaddis p.225/PDF277); em 6:17, para a nova aliança[?]; renovação seria ḥəddāse ou ḥaddəso (p.226/PDF278). A marca fica pela leitura verbal do apoio e por renovei em 6:19.
- ገምጸ: inclinar-se, 8:15 (Leslau gamaṣa I p.195/PDF247: incline, bend). Antes volta-se, do apoio.
- ድንጋግ: ribanceira em 8:15, onde margens já traduz ከናፍረ no mesmo versículo; margem em 45:10. Variação por contexto.
- መርቄ: quente, 8:30, como predicado (Leslau marqe p.473/PDF525: oppressive heat); calor em 6:4.
- ቱስሕት: mistura, 8:30 (Leslau tusəḥt p.581/PDF633), nome; antes misturada.
- ውሣጤ, plural ውሣጥያት: partes interiores, 9:8 (Leslau wəsāṭe p.620/PDF672).
- ወፈጠ: cozer ao fogo, 10:20 (Leslau wafaṭa p.607/PDF659); o ወ é da raiz.
- መበለ: dominar, também em 10:3 e 10:6 (p.328/PDF380), como 19:28. Raiz distinta de ኰነነ.
- ሠረወ: extirpar, também em 10:30 (ትሤሮ, serás extirpado, antes arrancado), como 6:12.
- ድጕር ፡ ዕርፍ: viga do arado, 11:23 e 11:24 (Leslau dəgʷr p.127/PDF179: plough beam). ከተማ ፡ ዕርፍ: ponta do arado, 11:23 (katamā p.298/PDF350). ዕርፍ: arado (ʿərf p.70/PDF122).
- መትርፍ, particípio de አትረፈ: deixar sobrar, 15:33 (Leslau p.579/PDF631); o suplemento [sobra] saiu.
- ተናገረ com sufixo de segunda pessoa: ele te falou, 6:11, sujeito não expresso conservado.
- አኀዘ: começar, com outro verbo (10:1, 10:20); possuir na fórmula de herança ዘይእኅዝ (8:11, 8:12, 8:17, 8:24, 8:29), como o apoio permite (possess); tomar em 8:2 (tomar para si uma cidade), 9:9 e 9:14 (tomar uma parte). Ponto para Walber: unificar tomar e possuir nas partes da terra.
- ሎቱ ፡ ወለውሉዱ e ለሴም ፡ ወለውሉዱ: para si e para seus filhos, para Sem e para seus filhos; a preposição repetida não cai (L083).
- -ሰ: porém, também em 8:30 (ሴምሰ), 10:35 (ያፌትሰ) e 15:22.
- ወ de apódose, depois de oração temporal ou de gerúndio: e (6:1, 8:10, 15:22). Exceção já registrada: ወ jussivo depois de ordem, que (6:20, 6:32).

Transcrição corrigida (F37): 6:18, recebido አማስኑ, impresso አማሰኑ (CSCO510 p.38/PDF55, linha 8, ampliação; lema do aparato አማሰኑ; Leslau māsana p.366/PDF418). O português não muda.

Pontos levantados e não decididos, para Walber: ይክዑ no plural em 8:12 (derramam, sujeito incerto); ኢይክል, terceira pessoa, em 10:8 (não posso); ይትረፉ no plural em 10:9; o relativo እንተ sem par em 8:12 e 8:14; ቅሩብ ፡ ውስተ em 9:4.
"""
g.write_text(t, encoding="utf-8")
print("ok")

"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 36 a 40."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("- ከያደ: debulhadores, 40:4, com [?]: a forma do impresso, da raiz de keda, pisar, debulhar (Leslau p.301/PDF353); o CSCO511 julga o texto errado e traduz overseers.",
  "- ከያደ: debulhadores, 40:4, com [?]: a forma do impresso, da raiz de keda, pisar, debulhar (Leslau p.301/PDF353); o CSCO511 julga o texto errado e traduz overseers. A variante da maioria dos manuscritos, ምክያደ ou ምከያደ, é məkyād, threshing floor (p.301/PDF353), e daria eiras (revisão F49)."),
 ("- አኰነነ: constituir governante, 40:6, de መኰንን; አመበለ: fazer governar, 40:7, e መበለ: governar, 40:8 (Leslau mabbala p.328/PDF380).",
  "- አኰነነ: constituir governante, 40:6, de መኰንን; አመበለ: fazer dominar, 40:7, e መበለ: dominar, 40:8 (Leslau mabbala p.328/PDF380), como 10:3, 10:6 e 19:28. Antes fazer governar e governar; trocados na revisão F49."),
 ("- እንተ ፡ ጸብሐት: ao amanhecer, 32:6 (Leslau ṣabḥa p.545/PDF597: ʾənta ṣəbḥat, at dawn).",
  "- እንተ ፡ ጸብሐት: ao amanhecer, 32:6 e 37:18 (Leslau ṣabḥa p.545/PDF597: ʾənta ṣəbḥat, at dawn); em 37:18 era a cada manhã[?]."),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão do lote 36-40, 09/12/2026 (F49, frentes A e C)

Formas fixadas ou corrigidas na releitura dos capítulos 36 a 40 contra o impresso; páginas abertas em imagem nesta revisão.

- ሠረወ: extirpar, também em 36:9 (ይሤሮ, será extirpado; era arrancado), pela grafia ሤ (L090).
- ኀደገ com pessoa por objeto: abandonar, também em 37:2 (a ti abandonou) e 38:8 (abandonaram o pai deles morto).
- ተምዐ: irar-se, também em 37:1 (era irritar-se).
- መበለ e አመበለ: dominar e fazer dominar, 40:7 e 40:8, como 10:6 e 19:28.
- ውስተ: em, também em 38:4, 40:3, 40:6 e 40:8 (eram pelos e sobre); para, nos dois membros de 36:1 (vou para o caminho dos meus pais, para a casa eterna).
- እምውስተ: dentre, 39:6, como 27:8 (Leslau wəsta p.620/PDF672: ʾəm-wəsta, from within).
- እምይእዜ ፡ ወእስከ ፡ ለዓለም: de agora e até sempre, também em 36:8.
- እመ ... ወለእመ: se ... e se, também em 38:11 (era ou se), como 37:22.
- ወ depois de verbo negado: nem, 37:7 (Não vades nem façais).
- -ሰ: porém, também em 37:14, 39:2 e 39:5.
- ዘከመ: como, também em 39:18 (como Yosef lhe dissera), como 40:12.
- ሎቱ ፡ ለ + nome: a ele, a Yaaqob, 36:14, como 9:1.
- እስመ: pois[?], 39:18 (era embora[?]); o Leslau só dá sentidos causais e explicativos (ʾəsma p.43/PDF95); quando e embora ficam na nota.
- ዘያስተርኢ: os mandamentos que aparecem[?], 36:20, sem o [lhe]; o Leslau registra a locução zayāstarʾi, visible (raʾya p.459/PDF511). A marca de 36:20 passou de geração para dividiu (ፈለጠ, instável no aparato).

Pontos levantados e não decididos, para Walber: numeral composto com ወ (ዐሠርቱ ፡ ወሰብዐቱ): o livro tem dez e sete em 3:17 e 5:31 e dezessete, doze e dezoito em 30:2, 38, 39:2 e 40:12; ክረምት como anos em 40:11-12 e invernos em 13:12 e 22:7; -ኒ depois de pronome em 36:6 (አነኒ); 37:23 ይሠረዉ, ativo plural, traduzido sejam extirpados; 37:12 o subjuntivo ይምርሖሙ vertido por gerúndio; 37:3 ele e 38:1 nós, pronomes sem par no ge’ez e sem colchetes; 37:21 ወከመ ፡ ኢ depois de negação (e para não).
"""
g.write_text(t, encoding="utf-8")
print("ok")

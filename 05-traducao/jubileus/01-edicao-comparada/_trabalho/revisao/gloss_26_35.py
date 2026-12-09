"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 26 a 35."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("- አስተአከየ: escarnecer [?], 26:8; a grafia não separa ʾastaʾakaya, fazer o mal, de ʾastaʾākaya, escarnecer (p.17/PDF69).",
  "- አስተአከየ: fazer o mal, 26:8; o impresso tem አ breve, grafia de ʾastaʾakaya, fazer o mal, e não de ʾastaʾākaya, escarnecer (p.17/PDF69; CSCO510 p.144/PDF161, linha 10, e aparato com 9 e 63 também com አ). Revisto na revisão F49; antes escarnecer [?]."),
 ("ዐዛ: fragrância [?], 26:22, sem verbete.",
  "ዐዛ: fragrância, 26:22; o lema do aparato é መዐዛ, de maʿazā, fragrance (Leslau p.328/PDF380); marca retirada na revisão F49."),
 ("- መላእክት: chefes, 15:20, como መልአክ em 10:8; anjo nos demais lugares.",
  "- መላእክት: chefes, 15:20 e 31:15 (Leslau malʾak p.303/PDF355: governor, prince, chief), como መልአክ em 10:8; anjo nos demais lugares."),
 ("- ተማሠጠ: arrebatar, 34:5, ativo pela forma com ā (p.369/PDF421), com [?].",
  "- ተማሠጠ: arrebatar, 34:5, ativo pela forma com ā (p.369/PDF421); o passivo ተመሥጡ é só dos mss. 21 e 38. Marca retirada na revisão F49."),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão dos lotes 26-30 e 31-35, 09/12/2026 (F49, frentes A e C)

Formas fixadas ou corrigidas na releitura dos capítulos 26 a 35 contra o impresso; páginas abertas em imagem nesta revisão.

- ሠረወ: extirpar, também em 26:34 (extirpará; a nota tinha arrancará), pela grafia ሤ (L090).
- ኀደገ com pessoa por objeto: abandonar, também em 27:6, 27:15, 27:24 e 29:18. ኀደግዎ (27:6) e ኀደጉኪ (28:16) são primeira pessoa: o k da terminação se assimila ao g da raiz e não se escreve (Dillmann, Ethiopic Grammar, §54 p.103/PDF140 e §102 p.206/PDF243).
- በዛቲ ፡ ዕለት e በዝ ፡ ዕለት: neste dia, também em 29:7, 29:13 e 34:13, como 2:30, 24:25, 34:19, 36:15, 36:18 e 50:9.
- ባሕቱ: só, contudo (Leslau bāḥəttu p.92/PDF144: only, but, however): só então em 27:6; contudo em 27:26, como 35:6. ወባሕቱ no começo da oração segue a convenção do livro (mas, porém, contudo).
- ውስቴታ: nela, 27:21, como 3:12, 6:2 e 8:3.
- ፈድፋደ ፡ ጥቀ: muitíssimo, muito, 32:18, como 25:2 e 36:23.
- እንተ ፡ ጸብሐት: ao amanhecer, 32:6 (Leslau ṣabḥa p.545/PDF597: ʾənta ṣəbḥat, at dawn).
- ሐሪፍ ፡ ዘርአ: de colher[?] a semente, 32:12; ሐሪፍ é infinitivo com objeto.
- ሐዩው: vida, 33:15, pela raiz ḥyw (Leslau ḥaywa p.252/PDF304); a vocalização exata não é lema.
- እመ ... ወእመ: se ... e se, 26:16 e 30:14 (antes ou se).
- -ሰ: porém, também em 26:3, 26:25, 29:9, 29:13, 29:14, 30:2, 30:22, 31:7, 32:33 e 35:7. -ኒ: também, em 27:27 e 35:22.
- ዘ depois de አምሰለ, supor: a conjunção que, 28:3 (Leslau za p.629/PDF681).
- ለአኪት: criada, 28:3, feminino de laʾāki (Leslau p.303/PDF355).

Transcrição: 26:22, o impresso tem ወዐዛ na linha 6 e o lema do aparato tem መዐዛ (CSCO510 p.146/PDF163); a forma recebida fica (F37), e o sentido não muda.

Pontos levantados e não decididos, para Walber: -ኒ depois de pronome também em 27:6 (ወእመኒ), 30:11, 35:15 e 35:17; ይኩን jussivo traduzido por será em 26:28 e 26:33; 32:18 አልህቀከ, talvez ሀ no impresso (perfeito), também em 15:4, 15:8 e 15:20; ሕዝብ singular com verbo plural em 31:17-18.
"""
g.write_text(t, encoding="utf-8")
print("ok")

"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 16 a 25."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("- ቃውም: duradouro [?], 19:18 (Leslau qāwm p.455/PDF507; qawāmi).",
  "- ቃውም: protetor [?], 19:18 (Leslau qāwm p.455/PDF507: sponsor, patron, defender, protector; duradouro, da primeira versão, era sentido de qawāmi, outra palavra da página; revisto na revisão F49)."),
 ("መናቅዕ: coxas [?], 21:8 (manqəʿt p.399/PDF451).",
  "መናቅዕ: coxas, 21:8 (manqəʿt, plural manāqəʿ, p.399/PDF451: thigh; marca retirada na revisão F49)."),
 ("satarobilon [?] (ሰጠሮቢሎን, pinheiro no Leslau)",
  "satarobilon (ሰጠሮቢሎን, saṭrobilon p.519/PDF571: pine; transliterado porque pinheiro traduz ጲጢን; marca retirada na revisão F49)"),
 ("ጽልዓን, ódio [?] (p.554/PDF606; o CSCO511 lê ferida).",
  "ጽልዓን, ferida (raiz ṣlʿ: Leslau ṣalʿa p.554/PDF606, wound; o ódio da primeira versão era ṣəlʾān, raiz com ʾ; revisto na revisão F49)."),
 ("- ወተቈርዐ: gravado [?], 24:33; sem lema qʷ-r-ʿ no Leslau, e o impresso reaberto confirma ዐ.",
  "- ወተቈርፀ: gravado, 24:33; passivo de ቈረጸ, engrave (Leslau qaraṣa p.444/PDF496), com ፀ por ጸ. Transcrição retificada na revisão F49: recebido ወተቈርዐ, impresso ፀ (CSCO510 p.138/PDF155, linha 5, e lema do aparato)."),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão dos lotes 16-20 e 21-25, 09/12/2026 (F49, frentes A e C)

Formas fixadas ou corrigidas na releitura dos capítulos 16 a 25 contra o impresso; páginas do Leslau abertas em imagem nesta revisão.

- ሠረወ: extirpar, também em 20:4 (será extirpada), 24:31 e 24:33 (extirpá-lo), que tinham ficado arrancar por causa da grafia ሤ; título da nota de 24:29 acertado.
- ኀደገ com pessoa por objeto: abandonar, também em 22:29 (não o abandones) e 23:11 (os abandonará), pela regra da revisão da coerência.
- ተንሥአ: levantar-se, também em 22:22 (se levantaram[?] ... se levantarão), onde a primeira versão tinha foram tirados, que pediria ተነሥአ.
- ፍቁር: amado, particípio (Leslau fəqur p.164/PDF216), 19:20, sobre ele, o amado[?]; não ፍቅር, amor, que é a leitura de manuscritos variantes.
- ዘቀዳሚ: o anterior, 24:23 (za-qadāmi, former, previous, p.421/PDF473).
- ተበህለ com ኢ ... እንከ: não se diga mais, 21:10 (p.89/PDF141 e p.29/PDF81).
- አኅጥአ: fazer pecar, 21:19 (ʾaḫṭəʾa, cause to sin, p.268/PDF320); privar fica na nota.
- እምቅድመ: por causa, 23:18, sentido no texto e literal de diante na nota (p.421/PDF473).
- ዕሩየ ፡ ተዐርዮ: igualmente igualado, 16:24, figura etimológica (Leslau ʿarraya p.72/PDF124); partes saiu, porque não está no ge’ez.
- ውስተ ፡ እደ com nome no singular: na mão, também em 21:22, como 26:12, 30:6, 35:16, 36:9 e 48:9.
- ተአመነ: confiar; em 25:10, ተአመኒ, imperativo feminino sem objeto: confia que farei (o em mim da primeira versão não tinha palavra no ge’ez).
- -ሰ: porém, também em 19:13, 19:14, 23:10 e 24:7. -ኒ e -ሂ: também, em 16:8, 16:17, 16:23 e 20:4, um para cada partícula.
- እምይእዜ ፡ ወእስከ: de agora e até, também em 19:20, 19:28 e 23:11.

Transcrição corrigida (F37): 24:33, recebido ወተቈርዐ, impresso ወተቈርፀ (CSCO510 p.138/PDF155, linha 5, ampliação; lema do aparato com a mesma letra; Leslau p.444/PDF496). Erros tipográficos do impresso lidos na nota, com a letra mantida no ge’ez de trabalho: 16:28 እስወ (እስመ), 16:30 ወስተ (ውስተ), 17:1 ደስሐቅ (ይስሐቅ, lema do aparato).

Pontos levantados e não decididos, para Walber: -ኒ depois de pronome (E tu, ou E tu também, 23:32; o livro varia); ሊቃናት (23:19) e አዕሩግ (23:16), ambos anciãos; ይትኌለቁ no plural com descendência em 19:22, como 8:12 e 10:9; verbos negados de primeira pessoa com ይ- em 25:4-10, como 10:8.
"""
g.write_text(t, encoding="utf-8")
print("ok")

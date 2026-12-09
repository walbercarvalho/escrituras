"""Acerta GLOSSARIO.md depois da revisão F49 dos capítulos 46 a 50 (frente A só no 46; frente C em 46-50)."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
trocas = [
 ("- ሥራይ: feitiçaria, 48:9, com [?] no plural (Leslau śərāy p.536/PDF588); o feiticeiro seria ዘሥራይ.",
  "- ሥራይ: feitiçaria, 48:9, no plural ሥራያት, feitiçarias (Leslau śərāy p.536/PDF588); o feiticeiro é za-śərāy, plural ʾəlla śərāy, sabʾa śərāy. Antes feitiçarias[?]; fechado na revisão F49."),
 ("- ይዳለጉ: ousados, 48:14, com [?] (Leslau dalaga p.131/PDF183); a forma do texto não está impressa no verbete.",
  "- ይዳለጉ: ousados, 48:14, como 37:6 (Leslau dalaga I p.131/PDF183: be bold, be ardent for battle; a vogal longa é a de tadālaga). Antes ousados[?]; fechado na revisão F49."),
 ("- እልፍ: miríade, 48:14, com [?] (Leslau ʾəlf p.19/PDF71: mil e dez mil).",
  "- እልፍ: miríade, 48:14 (Leslau ʾəlf p.19/PDF71: thousand, ten thousand, myriad); o mesmo versículo diz mil por ዐሠርቱ ፡ ምእት. Antes cem miríades[?]; fechado na revisão F49. 23:31 tem አእላፍ milhares (fora do lote)."),
 ("- ይሠጠው: ser aceita, 50:11, com [?] (Leslau tasaṭwa p.519/PDF571, grafado com ሰ).",
  "- ይሠጠው: ser aceita, 50:11 (Leslau *saṭawa, tasaṭwa p.519/PDF571, grafado com ሰ; o manuscrito 20 tem ይሰጠው, e ሠራዊት de 49:18 tem a mesma troca de letra). Antes que seja aceita[?]; fechado na revisão F49."),
]
for a, b in trocas:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + """

## Jubileus: revisão do lote 46-50, 09/12/2026 (F49, frente A no 46, frente C em 46-50)

Formas fixadas ou corrigidas na revisão dos capítulos 46 a 50 contra o impresso; páginas abertas em imagem nesta revisão.

- ሊቃነ ፡ ገባር: chefes de trabalhadores, 46:14 (Leslau liqa gabbār p.178/PDF230: taskmaster, foreman); ግብር só em 48 58. Antes com [?].
- ማኅፀት: ferir, 49:15; o aparato tem ምሕፀት em 12 17 44 47 63, nome verbal de maḥaṣa, grafado também maḥaḍa (Leslau p.337/PDF389: smite, injure). Antes para ferir[?].
- እከየሰኬ: o mal, 48:10: እከየ, acusativo de እከይ (Leslau ʾəkay p.17/PDF69), com -ሰ e -ኬ; singular (era os males[?]). As partículas -ሰ e -ኬ continuam sem par no português, como o -ኬ de 44:5.
- ወስቴቱ: nela, 49:21, lido como ውስቴቱ, como ወስተ de 16:30; a letra do impresso fica. Antes nela[?].
- ተዐድዉ: atravessaram, 49:23, terceira pessoa do plural, como o texto (Leslau taʿadwa p.56/PDF108); era atravessastes. A marca [?] fica: a troca de pessoa pode ser falha da transmissão.
- በዕለት: no dia, 46:6, literal (era de dia); a marca [?] fica (Leslau ʿəlat p.603/PDF655).
- በመዋዕል ፡ አመ: nos dias em que, também em 46:5 (era no tempo em que), como 28:9 e 49:19.
- -ሰ: porém, também em 46:13 (ወእመ ፡ አኮሰ, e, se não, porém).
- ወ que abre numeral: e, também em 46:3 (E dezessete anos); o ወ interno do numeral segue a convenção atual.

Pontos levantados e não decididos, para Walber: os capítulos 47 a 50 não tiveram frente A (F49), e contar_e.py aponta "e" caído de verdade neles (48:4, três ወላዕለ com um e; 50:5, lista de quatro ወ com um e); 48:10, -ሰ e -ኬ de እከየሰኬ e ወፈውሰ vertido mas a cura, contra o e ..., porém fixado; 48:18, ተቀንዩ, que o editor dá como passivo (they were made to work) e o português dá serviram; 46:1, 46:7, 46:13 e 46:15, achados do leitor A sem troca (እኅዋሁ plural, ele sem colchetes, ሕዝበ com verbo plural, ላዕሌሆሙ só pelo pronome).
"""
g.write_text(t, encoding="utf-8")
print("ok")

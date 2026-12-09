"""Acerta REVISAO-PENDENTE.md depois da revisão F49 dos capítulos 46 a 50."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[5]
L = "05-traducao/jubileus/01-edicao-comparada"
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("46:14", "48:9", "48:10", "49:15", "49:21", "50:11"):
    assert t.count(f"\n| {u} | ") == 1, u
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
for a, b in (("| 46:6 | Fazer jurar; de dia;", "| 46:6 | Fazer jurar; no dia;"),
             ("| 49:23 | Agitação; atravessastes;", "| 49:23 | Agitação; atravessaram;")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + f"""

## Jubileus 46-50: revisão F49, 09/12/2026

Frente A (releitura palavra por palavra) só no capítulo 46, como a F49 delimita; frente C nas marcas [?] dos capítulos 46 a 50, contra o impresso CSCO510, com o aparato e o Leslau em imagem (método F50 e F52). Marcas: eram 27; ficam 19. No livro: 193 para 185. Relatório: [lote 46-50]({L}/_trabalho/revisao/lote-46-50/RELATORIO.md).

Retiradas, com a página aberta:

- 46:14, chefes de trabalhadores: a locução liqa gabbār, taskmaster (Leslau p.178/PDF230); ግብር só em 48 58 (CSCO510 p.239/PDF256).
- 48:9, feitiçarias: ሥራያት, plural de ሥራይ; o feiticeiro é za-śərāy (Leslau p.536/PDF588).
- 48:10, O mal (antes Os males[?]): እከየ, acusativo de እከይ, com -ሰ e -ኬ; o aparato separa os lemas (CSCO510 p.243/PDF260); Leslau ʾəkay p.17/PDF69.
- 48:14, cem miríades e ousados: እልፍ, myriad (Leslau p.19/PDF71), e o versículo diz mil por ዐሠርቱ ፡ ምእት; ይዳለጉ de dalaga I, be bold (p.131/PDF183), como 37:6. A marca de três fica.
- 49:15, para ferir: ምሕፀት em 12 17 44 47 63 (CSCO510 p.249/PDF266), nome verbal de maḥaṣa, smite, injure (Leslau p.337/PDF389).
- 49:21, nela: ወስቴቱ lido como ውስቴቱ, como ወስተ de 16:30; o aparato não tem lema (CSCO510 p.251/PDF268).
- 50:11, que seja aceita: tasaṭwa com ሰ (Leslau p.519/PDF571); ይሰጠው no manuscrito 20 (CSCO510 p.254/PDF271).

Reformuladas, com a marca mantida: 46:6 (de dia passou a no dia[?]; Leslau ʿəlat p.603/PDF655), 49:23 (atravessastes passou a atravessaram[?], a pessoa do texto; Leslau p.56/PDF108); só a nota em 46:1, 46:6 (Ermon), 46:10, 46:15, 48:2, 48:6, 48:14 (por baixo), 48:18, 49:13, 49:14, 49:16, 49:20, 49:22, 49:23 (agitação), 50:8 e 50:9.

Sem mudança: 48:14 (três).

Achados sem troca, para revisão futura: 47 a 50 sem frente A, com "e" caído de verdade apontado pelo contador (48:4, 50:5 e outros); 48:10 -ሰ e -ኬ de እከየሰኬ e ወፈውሰ mas a cura; 48:18 ተቀንዩ passivo no inglês e serviram no português; 46:1 እኅዋሁ plural; 46:7 ele sem colchetes; 46:13 ሕዝበ com verbo plural; 46:15 ላዕሌሆሙ só pelo pronome.
"""
rp.write_text(t, encoding="utf-8")
print("ok")

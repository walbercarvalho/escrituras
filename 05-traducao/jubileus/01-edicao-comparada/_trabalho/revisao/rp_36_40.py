"""Acerta REVISAO-PENDENTE.md depois da revisão F49 dos capítulos 36 a 40."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[5]
L = "05-traducao/jubileus/01-edicao-comparada"
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("37:18",):
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
for a, b in (("| 39:18 | Embora; esquecer |", "| 39:18 | Pois; esquecer |"),):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + f"""

## Jubileus 36-40: revisão F49, 09/12/2026

Releitura dos capítulos 36 a 40 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C; método F50 e F52). Marcas: eram 11; ficam 10. Relatório: [lote 36-40]({L}/_trabalho/revisao/lote-36-40/RELATORIO.md).

Retirada, com a página aberta: 37:18, ao amanhecer (antes a cada manhã[?]): ʾənta ṣəbḥat, at dawn (Leslau p.545/PDF597), como 32:6; o aparato não tem variante da locução (CSCO510 p.205/PDF222).

Reformuladas, com a marca mantida:

- 36:20, os mandamentos que aparecem[?], sem o [lhe] (Leslau zayāstarʾi, visible, p.459/PDF511); a segunda marca passou de geração para dividiu[?], porque o verbo ፈለጠ falta em vários manuscritos (CSCO510 p.201/PDF218).
- 37:20, a nota ganhou o aparato de ተፈልጣ; o português passou a da mãe delas[?], pelo sufixo feminino de እምእሞን.
- 38:1, terceira leitura, como tu (ኀበ, in comparison with, Leslau p.255/PDF307).
- 39:2, demonstrativo እላ ou እሉ (Leslau p.17/PDF69); só o ms. 38 tem እሉ.
- 39:9, a variante አጠየቀቶ é ʾaṭayyaqa, certificar (Leslau p.600/PDF652), e não ajuda.
- 39:18, pois[?] (antes embora[?]): o Leslau só dá a እስመ sentidos causais (p.43/PDF95); quando e embora ficam na nota.
- 40:4, a variante majoritária ምክያደ é məkyād, eira (Leslau p.301/PDF353).

Sem mudança: 36:15 (ት- de segunda pessoa masculina ou terceira feminina) e 40:9 (família de Yosef ou de Faron).

Achados da releitura sem troca, para revisão futura: numeral composto com ወ (39:2 dezessete, 40:12 dezoito, 38:14 doze; 3:17 e 5:31 têm dez e sete); ክረምት anos em 40:11-12 e invernos em 13:12 e 22:7; 36:6 አነኒ sem também; 36:20 o ዘ de ዘመዋዕለ sem par; 37:3 ele e 38:1 nós sem par no ge’ez; 37:12 ይምርሖሙ, subjuntivo, vertido por gerúndio; 37:21 ወከመ ፡ ኢ depois de negação; 37:23 ይሠረዉ, ativo, traduzido sejam extirpados; 38:14 ዘ lido como relativo, com [puseram], ou como genitivo; 40:9 ግብድ no impresso (forma recebida mantida).
"""
rp.write_text(t, encoding="utf-8")
print("ok")

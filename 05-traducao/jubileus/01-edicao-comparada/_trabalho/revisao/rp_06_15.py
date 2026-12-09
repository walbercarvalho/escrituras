"""Acerta REVISAO-PENDENTE.md depois da revisão F49 dos capítulos 6 a 15."""
import pathlib
rp = pathlib.Path(__file__).resolve().parents[5] / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("6:11", "8:15", "8:30", "9:8", "10:3", "10:6", "10:30", "11:23", "11:24", "13:1", "14:9", "15:23", "15:33", "15:34"):
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
t = t.replace("| 6:17 | Festa da semana e renovação |", "| 6:17 | Festa da semana e nova aliança |")
t = t.replace("| 6:21 | Dupla e a sua celebração |", "| 6:21 | A sua celebração |")
L = "05-traducao/jubileus/01-edicao-comparada"
t = t.rstrip("\n") + f"""

## Jubileus 6-15: revisão F49, 09/12/2026

Releitura dos capítulos 6 a 15 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C). Marcas: eram 67 (42 em 6-10, 25 em 11-15); ficam 46 (30 e 16). Relatórios: [lote 6-10]({L}/_trabalho/revisao/lote-06-10/RELATORIO.md) e [lote 11-15]({L}/_trabalho/revisao/lote-11-15/RELATORIO.md).

Retiradas, com o verbete aberto:

- 6:11, ele te falou: ተናገረከ, perfeito de terceira pessoa com sufixo de segunda; o sujeito não expresso fica ele, indeterminado como no ge’ez. [J06-N11]({L}/jubileus-06.md#j06-n11).
- 6:21, dupla: Leslau ʿaṣafa p.74/PDF126, kəlʾe ʿəṣufāt, twofold. A marca de a sua celebração continua.
- 8:15, inclina-se (antes volta-se) e ribanceira: Leslau gamaṣa p.195/PDF247 e dəngāg p.137/PDF189. [J08-N15]({L}/jubileus-08.md#j08-n15).
- 8:30, quente e mistura (antes misturada): Leslau marqe p.473/PDF525 e tusəḥt p.581/PDF633. [J08-N30]({L}/jubileus-08.md#j08-n30).
- 9:8, partes interiores: Leslau wəsāṭe p.620/PDF672. [J09-N08]({L}/jubileus-09.md#j09-n08).
- 10:3 e 10:6, dominem: Leslau mabbala p.328/PDF380. [J10-N03]({L}/jubileus-10.md#j10-n03).
- 10:20, cozeram: Leslau wafaṭa p.607/PDF659. A marca de rebocavam continua.
- 10:21, estádios: Leslau maʿarāf p.69/PDF121, medida de comprimento. As marcas do tijolo e da altura continuam.
- 10:30, serás extirpado (antes arrancado): mesmo verbo de 6:12, ሠረወ, extirpar no glossário; Leslau śərw p.535/PDF587. [J10-N30]({L}/jubileus-10.md#j10-n30).
- 11:23 e 11:24, viga do arado (antes armação) e ponta do arado: Leslau dəgʷr p.127/PDF179 e katamā p.298/PDF350. [J11-N23]({L}/jubileus-11.md#j11-n23).
- 13:1, carvalho, e 13:6, balan: Leslau p.144/PDF196 e balan p.96/PDF148; balan fica transliterado para não se confundir com ድርስ no mesmo versículo, como em 32:30. A marca de libanos continua.
- 14:9, cabra: Leslau ṭali p.590/PDF642.
- 15:23, prepúcio: Leslau maksab p.295/PDF347.
- 15:33, deixarão sobrar (antes deixarão [sobra]): መትርፍ, particípio de አትረፈ; Leslau p.579/PDF631. [J15-N33]({L}/jubileus-15.md#j15-n33).
- 15:34, desta [ordenação] eterna: o demonstrativo feminino ዛቲ é o de በዛቲ ፡ ሥርዓት em 15:33; os colchetes continuam.

Reformuladas no texto, com a marca mantida: 6:7 (em vossas almas, antes por vossas almas) e 6:17 (para a nova aliança, antes renovação da aliança). Notas ampliadas com o aparato e o apoio, sem troca no texto: 6:2, 6:14, 6:17, 6:19, 6:23, 6:32, 8:6, 8:20, 10:26, 11:1, 11:8, 13:6, 13:8, 13:13, 13:15, 14:14, 14:17, 15:25 e 15:32. Em 13:13 a nota antiga dizia que o sufixo podia antecipar Soray, o que a concordância não permite; em 14:17 a nota citava ስፍሕ, e o impresso tem ስፋሔ.

Achados da releitura sem troca, para revisão futura: 8:12 ወይክዑ no plural (derramam, sujeito incerto); 8:12 e 8:14, o relativo እንተ sem par no português; 9:4 ቅሩብ ፡ ውስተ; 10:8 ኢይክል, terceira pessoa, contra não posso; 10:9 ይትረፉ no plural com a décima parte; 10:26 ሰሞ, falta procurar a forma no dicionário (F37).
"""
rp.write_text(t, encoding="utf-8")
print("ok")

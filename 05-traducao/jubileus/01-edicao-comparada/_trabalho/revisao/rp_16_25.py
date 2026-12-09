"""Acerta REVISAO-PENDENTE.md e o título da nota J22-N22 depois da revisão F49 dos capítulos 16 a 25."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[5]
dp = R / "05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-22-dados.json"
d = json.loads(dp.read_text(encoding="utf-8"))
r = next(x for x in d["registros"] if x["unidade"] == "22:22")
assert r["nota_titulo"] == "Odiados; tirados"
r["nota_titulo"] = "Odiados; se levantaram"
dp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("16:28", "16:30", "17:1", "21:10", "23:18", "23:27", "24:23", "24:33"):
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
L = "05-traducao/jubileus/01-edicao-comparada"
for a, b in (("| 19:18 | Povo duradouro |", "| 19:18 | Povo protetor |"), ("| 19:20 | Com amor |", "| 19:20 | O amado |")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
ini = t.index("\n| 22:13 | ") + 1
fim = t.index("\n", ini) + 1
t = t[:fim] + f"| 22:22 | Se levantaram | [J22-N22]({L}/jubileus-22.md#j22-n22) |\n" + t[fim:]
t = t.rstrip("\n") + f"""

## Jubileus 16-25: revisão F49, 09/12/2026

Releitura dos capítulos 16 a 25 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C; método F50 e F52). Marcas: eram 46 (16 em 16-20, 30 em 21-25); ficam 35 (13 e 22). Relatórios: [lote 16-20]({L}/_trabalho/revisao/lote-16-20/RELATORIO.md) e [lote 21-25]({L}/_trabalho/revisao/lote-21-25/RELATORIO.md).

Retiradas, com a página aberta:

- 16:28, pois, e 16:30, em: o impresso tem እስወ e ወስተ, erros tipográficos sem lema no aparato; só cabem እስመ e ውስተ (Leslau ʾəsma p.43/PDF95, wəsta p.620/PDF672). A letra do impresso fica no ge’ez de trabalho (F37).
- 17:1, Yeshaq: o lema do aparato da mesma página, ወልዱ ፡ ይስሐቅ] tr. 20, mostra que ደስሐቅ é erro tipográfico (CSCO510 p.99/PDF116).
- 21:8, coxas: Leslau manqəʿt, plural manāqəʿ, p.399/PDF451. A marca de envolto continua.
- 21:10, não se diga mais: passivo tabəhla, be said (p.89/PDF141), e ʾi-verbo ʾənka, no longer (p.29/PDF81).
- 21:12, satarobilon: Leslau saṭrobilon p.519/PDF571, pine; fica transliterado. As marcas de burati, tanak, qedar e arbat continuam.
- 21:19, faz a terra pecar: causativo ʾaḫṭəʾa, cause to sin (p.268/PDF320). A marca de e o sangue continua.
- 23:13, ferida sobre ferida (antes ódio sobre ódio): ጽልዓን tem ዓ, raiz ṣlʿ, wound (Leslau p.554/PDF606); ódio era ṣəlʾān, outra raiz. A marca de sakahkah continua.
- 23:18, por causa: sentido do latim e do hebraico suposto pelo CSCO511; o literal, de diante (p.421/PDF473), fica na nota.
- 23:27, dia após dias: a nota já dava a forma, o português ainda tinha dia de dias.
- 24:23, o anterior (antes o primeiro): za-qadāmi, former, previous (p.421/PDF473).
- 24:33, gravado: transcrição retificada, o impresso tem ወተቈርፀ (CSCO510 p.138/PDF155, linha 5; lema do aparato com a mesma letra), passivo de ቈረጸ, engrave (Leslau p.444/PDF496).

Reformuladas no texto, com a marca mantida: 19:18 (povo protetor[?], antes duradouro, que era sentido de outra palavra da página; Leslau qāwm p.455/PDF507) e 19:20 (sobre ele, o amado[?], antes com amor, que seguia manuscritos variantes; o texto-base tem o particípio ፍቁር, p.164/PDF216).

Nova marca: 22:22, se levantaram[?] ... se levantarão (antes foram tirados ... serão tirados). O impresso tem ተንሥኡ e ይትንሥኡ, levantar-se (Leslau p.578/PDF630), e não ተነሥአ, passivo de tomar; a leitura de VanderKam fica na nota.

Notas ampliadas com o aparato e os verbetes, sem troca no texto: 16:4, 16:18, 16:24, 16:31, 18:12, 19:10, 19:19, 20:2, 20:4, 20:6, 21:12 (arbat), 21:20, 22:13, 22:28, 23:21, 24:19 e 25:14.

Achados da releitura sem troca, para revisão futura: 19:22 ይትኌለቁ no plural (será contada); 21:4, o ለ de ወለእለ; 21:20 ትትዐቀብ, passivo ou reflexivo; 22:13, o -ሃ de ወአዳምሃ; 22:21 ይደምሰስ, talvez ይደመሰስ no impresso (dúvida de letra, F37 não concluída); 23:15 ለቀደምት; 23:16 ወየማነ, talvez ን no impresso; 23:22 ብልዐት, devoramento na análise; 23:25 [de anos] da análise; 24:16 e 24:18, sufixo singular -ዎ contra -nos; 25:4, verbos negados de primeira pessoa com ይ- (como 10:8); 25:19, indicativo ou optativo.
"""
rp.write_text(t, encoding="utf-8")
print("ok")

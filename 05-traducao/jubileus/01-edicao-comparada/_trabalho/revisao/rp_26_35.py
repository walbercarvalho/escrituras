"""Acerta REVISAO-PENDENTE.md e três títulos de nota depois da revisão F49 dos capítulos 26 a 35."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[5]
L = "05-traducao/jubileus/01-edicao-comparada"
for c, u, a, b in ((26, "26:8", "Liso; como quem escarnece", "Liso; como quem faz o mal"),
                   (27, "27:6", "Envelheceu; olhos pesados; se eu o deixar", "Envelheceu; olhos pesados; se eu o abandonar"),
                   (30, "30:13", "Desprezível para Esrael", "Desprezível [demais] para Esrael")):
    dp = R / f"{L}/_trabalho/jubileus-{c}-dados.json"
    d = json.loads(dp.read_text(encoding="utf-8"))
    r = next(x for x in d["registros"] if x["unidade"] == u)
    assert r["nota_titulo"] == a, u
    r["nota_titulo"] = b
    dp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("26:8", "26:22", "26:34", "27:6", "27:11", "28:3", "28:16", "31:15", "32:6", "33:15", "34:5"):
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
for a, b in (("| 30:13 | Desprezível para Esrael |", "| 30:13 | Desprezível [demais] para Esrael |"),
             ("| 32:12 | Colheita; quanto ao óleo |", "| 32:12 | Colher; quanto ao óleo |")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.rstrip("\n") + f"""

## Jubileus 26-35: revisão F49, 09/12/2026

Releitura dos capítulos 26 a 35 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C; método F50 e F52). Marcas: eram 33 (18 em 26-30, 15 em 31-35); ficam 21 (10 e 11). Relatórios: [lote 26-30]({L}/_trabalho/revisao/lote-26-30/RELATORIO.md) e [lote 31-35]({L}/_trabalho/revisao/lote-31-35/RELATORIO.md).

Retiradas, com a página aberta:

- 26:8, como quem faz o mal (antes escarnece): o impresso tem አ breve, grafia de ʾastaʾakaya (Leslau p.17/PDF69; CSCO510 p.144/PDF161, linha 10, e aparato).
- 26:22, fragrância: lema do aparato መዐዛ, maʿazā, fragrance (Leslau p.328/PDF380).
- 26:34, inteiramente: kʷəllo como advérbio, altogether (Leslau p.281/PDF333).
- 27:6, se eu o abandonar, e 28:16, abandonei: primeira pessoa com o k assimilado ao g da raiz (Dillmann §54 p.103/PDF140 e §102 p.206/PDF243).
- 27:11, [te] faça crescer: ʾalhaqa, ʾalhəqa, make grow (Leslau p.309/PDF361); o te vai entre colchetes, porque o verbo não tem sufixo.
- 28:3, [por] criada: laʾāki, servant (Leslau p.303/PDF355); e que ela [era] Rahel: ዘ é a conjunção que (p.629/PDF681).
- 31:15, chefes: malʾak, pl. malāʾəkt, governor, prince, chief (Leslau p.303/PDF355), como 15:20.
- 32:6, ao amanhecer (antes [cada manhã] que amanhecia): ʾənta ṣəbḥat, at dawn (Leslau p.545/PDF597).
- 33:15, vida: raiz ḥyw (Leslau p.252/PDF304), como o infinitivo de 33:14.
- 34:5, arrebataram: ተማሠጡ, com ā, é ativo (Leslau p.369/PDF421); o passivo é de 21 e 38.

Reformuladas, com a marca mantida: 26:15, 26:33, 28:27 (kabo; o árabe de Berger é kabā), 28:28, 29:14 (a variante é ኣመ, não ዐመ), 30:13 (desprezível [demais] para[?] Esrael, pela comparação de እም), 31:2, 32:3, 32:12 (de colher[?] a semente), 32:18, 34:8, 35:8 e 35:26. Sem mudança: 27:19, 28:14, 31:1 e 33:1 (início do mês, regra do glossário), 33:19 e 35:22.

Achados da releitura sem troca, para revisão futura: 26:22 ወዐዛ no texto e መዐዛ no lema (F37, forma recebida mantida); 26:28 e 26:33 ይኩን jussivo traduzido por será; 27:6 ወእመኒ sem par para o -ኒ; 29:6 ከመ vertido pelo infinitivo; 30:5 o sufixo -ዎሙ; 30:25 o segundo እምእለ; 31:17-18 ሕዝብ singular com verbos plurais; 31:28 o -ሰ de ከመሰ; 32:18 አልህቀከ, talvez ሀ no impresso; 34:13 ከመ vertido por dois-pontos; 35:12 ዘባረከ de terceira pessoa com teres abençoado; 35:13 multiplicou o mal nas suas obras, com palavras sem colchetes.
"""
rp.write_text(t, encoding="utf-8")
print("ok")

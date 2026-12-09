"""Acerta REVISAO-PENDENTE.md depois da revisão F49 dos capítulos 41 a 45."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[5]
L = "05-traducao/jubileus/01-edicao-comparada"
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for u in ("43:2", "44:19", "44:27"):
    assert t.count(f"\n| {u} | ") == 1, u
    ini = t.index(f"\n| {u} | ") + 1
    t = t[:ini] + t[t.index("\n", ini) + 1:]
t = t.rstrip("\n") + f"""

## Jubileus 41-45: revisão F49, 09/12/2026

Releitura dos capítulos 41 a 45 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C; método F50 e F52). Marcas: eram 14; ficam 11. Relatório: [lote 41-45]({L}/_trabalho/revisao/lote-41-45/RELATORIO.md).

Retiradas, com a página aberta:

- 43:2, disputa com eles (antes contende com eles[?]): ተጋአዘ como o glossário fixou em 24:19; Leslau tagāʾaza p.174/PDF226; o aparato tem o passivo ተገአዞሙ em 20 35 44 58 63 (CSCO510 p.224/PDF241).
- 44:19 e 44:27, criada (antes serva[?]): ለአኪታ é ለአኪት com o ለ da raiz, feminino de laʾāki, servant (Leslau p.303/PDF355), como 28:3; o aparato tem ልእክታ (CSCO510 p.231/PDF248 e p.232/PDF249).

Reformuladas, com a marca mantida (só a nota): 41:15 (aparato com os acréscimos de ንሑር; nenhum manuscrito tem ትንሣእ), 42:12 (Leslau kʷəll- p.281/PDF333 e aparato), 44:10 (literal os de animais; Leslau za p.629/PDF681), 44:13 (aparato de ፍኒሰወት), 44:33 (aparato), 45:12 (Leslau rābəʿta ʾəd, fourth part, p.460/PDF512).

Sem mudança: 42:20 (início do mês e estacte), 44:1 (Karan e início do mês), 45:1 (início do mês).

Achados da releitura sem troca, para revisão futura: ወይእዜኒ sem também (45:3); -ሂ e -ኒ depois de pronome (43:5, 44:10); -ኬ de 44:5 (አነኬ); እመቦ ፡ ከመ talvez em 42:11 e se acaso em 14:22 e 44:3; 40:4 diante da face da fome e 45:8 por causa da fome; 41:26 ኀደገ afastará; o -ሃ dos nomes próprios (45:2 ያዕቆብሃ); 43:11 e 43:13 ለነ depois de አቡነ; 43:9 com que sem colchetes; numeral composto com ወ; 37:2 ተጋአዘ ainda contenderam (fora do lote).
"""
rp.write_text(t, encoding="utf-8")
print("ok")

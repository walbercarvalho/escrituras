"""Acerta pendências e REVISAO-PENDENTE.md depois das propostas aceitas do lote 1-5 (F49)."""
import json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[6]
TRAB = RAIZ / "05-traducao/jubileus/01-edicao-comparada/_trabalho"

def ler(n): return json.loads((TRAB / n).read_text(encoding="utf-8"))
def gravar(n, o): (TRAB / n).write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# capítulo 1: 1:11 e 1:15 sem marca
p1 = [q for q in ler("jubileus-01-pendencias.json") if q["unidade"] not in ("1:11", "1:15")]
gravar("jubileus-01-pendencias.json", p1)

# capítulo 3: marca nova em 3:25
p3 = ler("jubileus-03-pendencias.json")
r = next(x for x in ler("jubileus-03-dados.json")["registros"] if x["unidade"] == "3:25")
modelo = next(q for q in p3 if q["unidade"] == "3:6")
novo = {k: modelo[k] for k in ("material", "testemunho")}
novo.update({"unidade": "3:25", "original": r["geez"], "proposta": r["portugues"], "motivo": r["nota"], "nota": r["nota_id"]})
ordem = [x["unidade"] for x in ler("jubileus-03-dados.json")["registros"]]
p3.append(novo)
p3.sort(key=lambda q: ordem.index(q["unidade"]))
gravar("jubileus-03-pendencias.json", p3)

# REVISAO-PENDENTE.md
rp = RAIZ / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
for linha in ("| JUB-01-11 | 1:11 |", "| JUB-01-15 | 1:15 |"):
    ini = t.index(linha)
    t = t[:ini] + t[t.index("\n", ini) + 1:]
t = t.replace("| 3:6 | Trouxe a ela e foi retirada |", "| 3:6 | Trouxe a ela e se levantou |")
ini = t.index("| 3:24 | Teu retorno")
fim = t.index("\n", ini) + 1
t = t[:fim] + "| 3:25 | Da qual te levantaste (ተንሣእከ) | [J03-N25](05-traducao/jubileus/01-edicao-comparada/jubileus-03.md#j03-n25) |\n" + t[fim:]
t = t.replace("| 4:23 | Retirado e mundo |", "| 4:23 | Mundo |")
t = t.replace("| 5:23 | Sexto ano e início do mês |", "| 5:23 | Início do mês |")
t = t.rstrip("\n") + """

## Jubileus 1-5: revisão F49, 09/12/2026

Releitura dos capítulos 1 a 5 contra o impresso CSCO510, com o aparato e o Leslau em imagem (F49, frentes A e C). Marcas no lote: eram 46 em 39 unidades; ficam 43 em 39. Relatório: [revisão do lote 1-5](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-01-05/RELATORIO.md).

Retiradas:

- JUB-01-11, 1:11: ለስሒት é o nome səḥit, erro (Leslau p.494/PDF546); o texto fica para o erro, e a preposição conserva a ambiguidade entre finalidade e resultado. [J01-N12](05-traducao/jubileus/01-edicao-comparada/jubileus-01.md#n12).
- JUB-01-15, 1:15: o impresso traz እትራከቦሙ, forma tarākaba, encontrar-se (Leslau p.469/PDF521); o passivo seria outra forma, que não está no texto nem no aparato. [J01-N16](05-traducao/jubileus/01-edicao-comparada/jubileus-01.md#n16).
- 4:23, foi retirado: ተንሥአ é tanśəʾa, partir, levantar-se (Leslau p.578/PDF630); o passivo seria ተነሥአ, sem testemunho. O texto fica E partiu; a marca de mundo continua. [J04-N23](05-traducao/jubileus/01-edicao-comparada/jubileus-04.md#j04-n23).
- 5:23, dele: o [ano] suprido segue a fórmula de data do próprio capítulo (5:22, 5:31); a marca de início do mês continua. [J05-N23](05-traducao/jubileus/01-edicao-comparada/jubileus-05.md#j05-n23).

Nova:

- 3:25, da qual te levantaste[?]: ተንሣእከ é tanśəʾa, como ተንሥአት de 3:6; foste retirado seguia Gênesis. O sentido de origem e a leitura passiva continuam em aberto, como em 3:6. [J03-N25](05-traducao/jubileus/01-edicao-comparada/jubileus-03.md#j03-n25).

Reformuladas no texto, com a marca mantida: 1:4 (e da lei e do testemunho), 1:8 (que testemunhe), 1:24 (em todos os meus mandamentos), 3:1 (nos seis dias, forma plural da base), 3:6 (se levantou), 4:29 (foi sepultado primeiro). As demais tiveram só a nota ampliada com o aparato e o apoio.
"""
rp.write_text(t, encoding="utf-8")
print("ok")

"""Retificação da transcrição de Jubileus 4 achada na revisão F49 (lote 1-5).
Conferida na imagem do impresso CSCO510 p.23/PDF40 pelo leitor do capítulo e pela sessão principal.
Altera o ge'ez de trabalho (original.json, dados.json, pendências) e acrescenta o registro às retificações.
O original recebido não muda.
"""
import json, pathlib, sys

TRAB = pathlib.Path(__file__).parent.parent.parent
T = {"unidade": "4:14", "recebido": "ወበፍጸሜ ፡ ሳምን", "trabalho": "ወበፍጻሜ ፡ ሳምን",
     "fonte": "CSCO510 p.23/PDF40, linha 15, imagem ampliada; lema do aparato da mesma página: ፍጻሜ; Leslau fəṣṣāme p.169/PDF221",
     "motivo": "O impresso tem ጻ (ṣā), como em በፍጻሜ de 4:9; a transcrição tem ጸ. Mesmo sentido, ao fim; o português não muda.",
     "limite": "Apenas arquivos de trabalho alterados; original recebido preservado. Revisão F49, 09/12/2026."}

def ler(nome):
    return json.loads((TRAB / nome).read_text(encoding="utf-8"))

def gravar(nome, obj):
    (TRAB / nome).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

orig, dados, pend, ret = (ler(f"jubileus-04-{n}.json") for n in ("original", "dados", "pendencias", "retificacoes-transcricao"))
for lista in (orig, dados["registros"]):
    r = next(x for x in lista if x["unidade"] == T["unidade"])
    if r["geez"].count(T["recebido"]) != 1:
        sys.exit("forma recebida não achada uma vez")
    r["geez"] = r["geez"].replace(T["recebido"], T["trabalho"])
for r in pend:
    if r["unidade"] == T["unidade"] and T["recebido"] in r.get("original", ""):
        r["original"] = r["original"].replace(T["recebido"], T["trabalho"])
ret.append(T)
for n, o in (("original", orig), ("dados", dados), ("pendencias", pend), ("retificacoes-transcricao", ret)):
    gravar(f"jubileus-04-{n}.json", o)
print("1 retificação gravada")

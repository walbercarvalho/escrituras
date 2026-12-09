"""Aplica retificações de transcrição (F37) ao ge'ez de trabalho de um capítulo.
Uso: retificar.py ARQUIVO.json  (lista de {cap, unidade, recebido, trabalho, fonte, motivo})
Altera original.json, dados.json e pendências; acrescenta às retificações. O original recebido não muda.
"""
import json, pathlib, sys
T = pathlib.Path(__file__).parent.parent
def ler(n): return json.loads((T / n).read_text(encoding="utf-8"))
def gravar(n, o): (T / n).write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for t in json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")):
    c = t.pop("cap")
    orig, dados, pend, ret = (ler(f"jubileus-{c}-{n}.json") for n in ("original", "dados", "pendencias", "retificacoes-transcricao"))
    for lista in (orig, dados["registros"]):
        r = next(x for x in lista if x["unidade"] == t["unidade"])
        if r["geez"].count(t["recebido"]) != 1:
            sys.exit(f"{t['unidade']}: forma recebida não achada uma vez")
        r["geez"] = r["geez"].replace(t["recebido"], t["trabalho"])
    for r in pend:
        if r["unidade"] == t["unidade"] and t["recebido"] in r.get("original", ""):
            r["original"] = r["original"].replace(t["recebido"], t["trabalho"])
    t.setdefault("limite", "Apenas arquivos de trabalho alterados; original recebido preservado. Revisão F49, 09/12/2026.")
    ret.append(t)
    for n, o in (("original", orig), ("dados", dados), ("pendencias", pend), ("retificacoes-transcricao", ret)):
        gravar(f"jubileus-{c}-{n}.json", o)
    print("retificado", t["unidade"])

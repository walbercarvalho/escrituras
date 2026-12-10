"""Números do balanço atualizado de Jubileus (etapa 16 da revisão F49): tabela por capítulo e comparação
com o rascunho fechado em de93a72. Grava numeros.json e tabela.md nesta pasta."""
import json, pathlib, re, subprocess
A = pathlib.Path(__file__).resolve().parent
T = A.parents[1]
REPO = A.parents[5]
BASE = "de93a72"
linhas, tot, mud_tot, mud_por = [], [0] * 7, 0, {}
for c in range(1, 51):
    nome = f"jubileus-{c:02d}-dados.json"
    regs = json.loads((T / nome).read_text(encoding="utf-8"))["registros"]
    rel = (T / nome).relative_to(REPO).as_posix()
    antigo = json.loads(subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=REPO, capture_output=True, check=True).stdout.decode("utf-8"))["registros"]
    ant = {r["unidade"]: r["portugues"] for r in antigo}
    mud = sum(1 for r in regs if ant.get(r["unidade"]) != r["portugues"])
    marcas = sum(r["portugues"].count("[?]") for r in regs)
    um = sum(1 for r in regs if "[?]" in r["portugues"])
    marcas0 = sum(v.count("[?]") for v in ant.values())
    ret = len(json.loads((T / f"jubileus-{c:02d}-retificacoes-transcricao.json").read_text(encoding="utf-8")))
    con = len(json.loads((T / f"jubileus-{c:02d}-consultas.json").read_text(encoding="utf-8")))
    vals = [len(regs), len(regs), marcas0, marcas, um, ret, con]
    tot = [a + b for a, b in zip(tot, vals)]
    mud_tot += mud
    linhas.append(f"| {c} | {len(regs)} | {marcas0} | {marcas} | {um} | {mud} | {ret} | {con} |")
cab = "| Capítulo | Unidades | [?] em 09/12 | [?] agora | Unidades com [?] | Unidades com o português mudado | Retificações da transcrição | Consultas ao Leslau |\n|---|---:|---:|---:|---:|---:|---:|---:|"
linhas.append(f"| Total | {tot[0]} | {tot[2]} | {tot[3]} | {tot[4]} | {mud_tot} | {tot[5]} | {tot[6]} |")
(A / "tabela.md").write_text(cab + "\n" + "\n".join(linhas) + "\n", encoding="utf-8")
(A / "numeros.json").write_text(json.dumps({"base": BASE, "unidades": tot[0], "marcas_antes": tot[2], "marcas": tot[3], "unidades_com_marca": tot[4], "unidades_mudadas": mud_tot, "retificacoes": tot[5], "consultas": tot[6]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"marcas_antes": tot[2], "marcas": tot[3], "um": tot[4], "mud": mud_tot, "ret": tot[5], "con": tot[6]}))

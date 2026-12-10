"""Levanta texto, português e trecho de nota das unidades citadas nos pontos para Walber de cada lote (GLOSSARIO.md)."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
US = """4:5 1:19 1:20 12:29 5:19 8:12 8:14 9:4 10:8 10:9 23:32 23:19 23:16 19:22 25:4 25:5 25:6 25:7 25:8 25:9 25:10 27:6 30:11 35:15 35:17
26:28 26:33 32:18 15:4 15:8 15:20 31:17 31:18 36:6 37:23 37:12 37:3 38:1 37:21 45:3 43:5 44:10 44:5 42:10 42:11 14:22 44:3 40:4
41:26 3:7 45:2 43:11 43:13 43:9 48:18 46:1 46:7 46:13 46:15 50:8 50:12 49:7 49:22 49:15 48:14 49:16 47:4 47:8 47:12 49:17 49:19 8:10 10:7 42:13""".split()
regs = {r["unidade"]: r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]}
out = [f"## {u}\nGZ {regs[u]['geez']}\nPT {regs[u]['portugues']}\nTIT {regs[u]['nota_titulo']}\nNOTA {regs[u]['nota'][:900]}\n" for u in US]
(A / "unidades.md").write_text("\n".join(out), encoding="utf-8")

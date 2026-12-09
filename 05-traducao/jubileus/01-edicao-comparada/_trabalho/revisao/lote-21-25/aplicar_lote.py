"""Aplica as propostas aceitas do lote 1-5 aos dados e às pendências.

Lê aceitas.json: {"01": [índices aceitos em propostas-01.json], ...,
                  "ajustes": [{"cap": "01", "indice": n, "novo": "texto corrigido"}]}
Cada trecho antigo tem de ocorrer exatamente uma vez no campo; senão o script para sem gravar nada.
Grava aplicadas.json com o registro do que entrou.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).parent
TRAB = AQUI.parent.parent
aceitas = json.loads((AQUI / "aceitas.json").read_text(encoding="utf-8"))
ajustes = {(a["cap"], a["indice"]): a["novo"] for a in aceitas.get("ajustes", [])}

gravar, registro, erros = {}, [], []
for chave, indices in aceitas.items():
    if chave in ("ajustes", "recusadas") or not indices:
        continue
    cap = chave[:2]
    props = json.loads((AQUI / f"propostas-{chave}.json").read_text(encoding="utf-8"))
    dpath = TRAB / f"jubileus-{cap}-dados.json"
    ppath = TRAB / f"jubileus-{cap}-pendencias.json"
    dados = gravar.get(dpath) or json.loads(dpath.read_text(encoding="utf-8"))
    pend = gravar.get(ppath) or json.loads(ppath.read_text(encoding="utf-8"))
    por_un = {r["unidade"]: r for r in dados["registros"]}
    for i in indices:
        p = props[i]
        novo = ajustes.get((chave, i), p["novo"])
        r = por_un.get(p["unidade"])
        if r is None:
            erros.append(f"{chave}#{i} unidade {p['unidade']} não existe"); continue
        campo = p["campo"]
        n = r[campo].count(p["antigo"]) if p["antigo"] else 0
        if n != 1:
            erros.append(f"{chave}#{i} {p['unidade']} {campo}: antigo ocorre {n} vezes"); continue
        r[campo] = r[campo].replace(p["antigo"], novo)
        if campo == "portugues":
            for q in pend:
                if q.get("unidade") == p["unidade"] and p["antigo"] in q.get("proposta", ""):
                    q["proposta"] = q["proposta"].replace(p["antigo"], novo)
        registro.append({"cap": chave, "indice": i, "unidade": p["unidade"], "campo": campo,
                         "tipo": p["tipo"], "antigo": p["antigo"], "novo": novo})
    gravar[dpath], gravar[ppath] = dados, pend

if erros:
    print("\n".join(erros)); sys.exit(1)
for path, obj in gravar.items():
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(AQUI / "aplicadas.json").write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(registro)} trocas aplicadas")

"""34:12 e 34:18: ዐሡሩ / ዐሡር ordinal = décimo [dia], como 32:2, 32:33 e 28:18-23. Acrescenta a aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
f = T / "jubileus-34-dados.json"; d = json.loads(f.read_text(encoding="utf-8"))
reg = {r["unidade"]: r for r in d["registros"]}
def tr(u, campo, a, b):
    r = reg[u]; assert r[campo].count(a) == 1, (u, a); r[campo] = r[campo].replace(a, b)
    ap.append({"decisao": "F69", "unidade": u, "campo": campo, "antigo": a, "novo": b})
N = "ዐሡሩ: décimo [dia], ordinal, como ዐሡሩ ፡ ወራብዑ em 32:2 e ዐሡሩ ፡ ወአሚሩ em 32:33; os dias ordinais do livro ficam no décimo [dia], no nono [dia] (28:18), na forma da F69."
tr("34:12", "portugues", "no dia dez do sétimo mês", "no décimo [dia] do sétimo mês")
tr("34:18", "portugues", "que sofram no dez do sétimo mês", "que sofram no décimo [dia] do sétimo mês")
tr("34:18", "portugues", "no dia dez do sétimo mês", "no décimo [dia] do sétimo mês")
for u in ("34:12", "34:18"):
    assert "ዐሡሩ" in reg[u]["geez"] and N not in reg[u]["nota"]
    reg[u]["nota"] = reg[u]["nota"].rstrip() + " " + N
    ap.append({"decisao": "F69", "unidade": u, "campo": "nota", "antigo": "", "novo": N})
f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
out = [f"{u} | {reg[u]['nota_titulo']} || " + " / ".join(s for s in reg[u]["nota"].split(". ") if "dez" in s) for u in ("34:12", "34:18")]
(A / "dia34.md").write_text("\n".join(out), encoding="utf-8"); print("ok")

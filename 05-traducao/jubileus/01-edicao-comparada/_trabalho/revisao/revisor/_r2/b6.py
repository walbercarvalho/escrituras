import json, re
from pathlib import Path
W = Path(__file__).resolve().parents[3]
out = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        ws = [w.strip() for w in r["geez"].replace("።", " ").split("፡") if re.search(r"ክብ[ርረሮ]|ክቡር", w)]
        if ws:
            out.append(f"- {r['unidade']} {' '.join(ws)}: " + " | ".join(m.group(0) for m in re.finditer(r".{0,22}(glóri|honr|precios|nobre).{0,10}", r["portugues"])))
        if re.search(r"[Ii]mola", r["portugues"] + r.get("nota_titulo", "")):
            out.append(f"* imola {r['unidade']}: {r.get('nota_titulo','')} :: " + " | ".join(m.group(0) for m in re.finditer(r".{0,25}[Ii]mola.{0,15}", r["portugues"])))
        if r["unidade"].startswith("49:") and re.search(r"ጠብሕ|ጠብሐ|ጠቢሕ|ጥብሐ", r["geez"]):
            out.append(f"* tbh {r['unidade']}: {r['portugues'][:200]}")
Path(__file__).with_name("b6.md").write_text("\n".join(out) + "\n", encoding="utf-8")

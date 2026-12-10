import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent
out = []
for a in json.loads((A / "aplicadas.json").read_text(encoding="utf-8")):
    if a["decisao"] == "F63":
        out += [f"{a['unidade']} {a['campo']}: ...{m.group(0)}..." for m in re.finditer(r".{0,30}Faron.{0,12}", a["novo"])]
(A / "_faron.txt").write_text("\n".join(out), encoding="utf-8")

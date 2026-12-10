"""Unidades em que o número de e/nem do português caiu desde o último commit (HEAD)."""
import json, re, subprocess, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; R = A.parents[5]
E = re.compile(r"(?<!\w)(?:[eE]|nem|Nem)(?!\w)")
out = []
for c in range(1, 51):
    f = T / f"jubileus-{c:02d}-dados.json"
    rel = f.relative_to(R).as_posix()
    old = json.loads(subprocess.run(["git", "-C", str(R), "show", f"HEAD:{rel}"], capture_output=True, encoding="utf-8").stdout)
    o = {r["unidade"]: r["portugues"] for r in old["registros"]}
    for r in json.loads(f.read_text(encoding="utf-8"))["registros"]:
        a, b = len(E.findall(o[r["unidade"]])), len(E.findall(r["portugues"]))
        if b < a: out.append(f"{r['unidade']} {a}->{b}")
(A / "menos_e.md").write_text("\n".join(out), encoding="utf-8"); print(out)

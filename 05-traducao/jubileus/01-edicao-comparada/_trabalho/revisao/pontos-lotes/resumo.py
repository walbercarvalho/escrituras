import re, pathlib
A = pathlib.Path(__file__).resolve().parent
t = (A / "busca.md").read_text(encoding="utf-8")
secs = re.split(r"^# ", t, flags=re.M)[1:]
out = []
for s in secs:
    nome, *linhas = s.split("\n")
    itens = re.findall(r"- (\S+) \[(\S+)\] (.*)\n   PT (.*)", s)
    out.append(f"## {nome}: {len(itens)}")
    for u, w, ctx, pt in itens:
        out.append(f"{u} {w} | {pt[:110]}")
    if not itens:
        out += [l for l in linhas if l.startswith("- ")]
(A / "resumo.md").write_text("\n".join(out), encoding="utf-8")

import json, re, pathlib
T = pathlib.Path(__file__).resolve().parents[2]
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        for m in re.finditer(r"no (?:dia (?:um|dois|três|quatro|cinco|seis|sete|oito|nove|dez)\b|(?:primeiro|segundo|terceiro|quarto|quinto|sexto|sétimo|oitavo|nono|décimo)(?: \[dia\]| dia)) d[oe]", r["portugues"]):
            out.append(f"{r['unidade']} | {m.group(0)}")
pathlib.Path(__file__).with_name("dia.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))

import json, re, pathlib
T = pathlib.Path(__file__).resolve().parents[2]
AZ = re.compile(r"(?:አዘዘ|አዘዝ|አዘዙ|አዘዞ|ኤዝዝ|ኤዝዘ|ኤዝዞ|ኤዝዙ|አዝዝ|አዝዘ|አዝዞ|አዝዙ|እዙዝ|አዚዝ|ኤዛዝ|አዘዛ|ኤዝዛ|እዝዝ)\S*")
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        for m in AZ.finditer(r["nota"]):
            jan = r["nota"][m.end():m.end() + 80]
            if re.search(r"\b[Oo]rden(?!aç|anç)", jan): out.append(f"{r['unidade']} | {r['nota'][m.start():m.end()+90]}")
        if re.search(r"\b[Oo]rden(?!aç|anç)\w*", r["nota"]) and not AZ.search(r["nota"]):
            pass
pathlib.Path(__file__).with_name("notas79.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))

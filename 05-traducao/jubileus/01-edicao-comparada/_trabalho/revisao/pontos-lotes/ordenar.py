import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
AZ = re.compile(r"(?:አዘዘ|አዘዝ|አዘዙ|አዘዞ|ኤዝዝ|ኤዝዘ|ኤዝዞ|ኤዝዙ|አዝዝ|አዝዘ|አዝዞ|አዝዙ|እዙዝ|አዚዝ|ኤዛዝ|አዘዛ|ኤዝዛ)")
SR = re.compile(r"(?:ሠርዐ|ሠርዑ|ሠርዓ|ሥሩዕ|ሠራዒ|ሠርዕ|ሥራዕ|ሠርዖ|ሥርዕ|ሠርዒ|ሠርዕ|ሠራዕ)")
V = re.compile(r"\b[Oo]rden(?!aç|anç|s\b)\w*")
out = []; n = {"so_az": 0, "so_sr": 0, "ambos": 0, "nenhum": 0}
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        a = [w for w in ws if AZ.search(w)]; s = [w for w in ws if SR.search(w)]
        v = V.findall(r["portugues"]); vt = V.findall(r["nota_titulo"])
        if not (v or vt): continue
        k = "ambos" if a and s else "so_az" if a else "so_sr" if s else "nenhum"; n[k] += 1
        out.append(f"{k} {r['unidade']} AZ={len(a)} SR={len(s)} PT={','.join(v)} TI={','.join(vt)}")
(A / "ordenar.md").write_text("\n".join(sorted(out)), encoding="utf-8"); print(n)

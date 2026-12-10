import json, re
from pathlib import Path
W = Path(__file__).resolve().parents[3]
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]
out = []
T = [("ክብር", ["glóri", "honra"]), ("ፀዋግ", ["cruel"]), ("ሐቅል", ["campo"]), ("ኅሊና", ["pensamento"]), ("ስእለት", ["pedido"]),
     ("ዜነ", ["anunci"]), ("ሴሰ", ["sustent"]), ("መኰንን", ["governante"]), ("ወሰን", ["limite"]), ("ምሴት", ["tarde"]),
     ("ተርፈ", ["sobr"]), ("ነቅሀ", ["despert"]), ("ምሕረት", ["misericórdia"]), ("ኀረየ", ["escolh"]), ("ርኵስ", ["impur"]),
     ("ፈጸመ|ይፌጽም", ["complet"]), ("ጥሪት", ["bens"]), ("ፍልሰት", ["peregrin"]), ("መክብብ", ["assembl"]), ("አስተበቍ", ["suplic"]),
     ("ጸልእ", ["ódio"]), ("ንእሱ|ንእስ", ["juventude"]), ("ኂሩት", ["bondade"]), ("ሰዳይ", ["Saday"]), ("መዛግብት", ["depósito"]),
     ("ሲሲት", ["alimento"]), ("ብዕል", ["riqueza"]), ("ረቀይ", ["encantador"]), ("ጠብሐ|ጠቢሕ|ጠብሑ|ይጠብሑ", ["abat"]), ("አውዐ|ያውዕ", ["queim"]),
     ("ትእኅዙ|ትእኅዝ", ["possu"]), ("ደነስ", ["paga"]), ("ዐስብ|ዐስበ", ["paga"]), ("ሐፀነ", ["cri"]), ("ያሠምር|አሥመረ|አሠመረ", ["agrad"]),
     ("ይግሥሥ|ገሠሠ|ይግሥሠ", ["apalp"]), ("ተናዘዘ|ይናዝዝ", ["consol"]), ("ዘገቡ|ዘገበ", ["armazen"]), ("ምርሖ|መርሐ|ይመርሕ", ["conduz"])]
for pat, kws in T:
    hits = [r for r in regs if re.search(pat, r["geez"])]
    fora = [r for r in hits if not any(k in r["portugues"] for k in kws)]
    out.append(f"\n## {pat} {kws}: {len(hits)} unidades, {len(fora)} sem a palavra")
    for r in fora[:12]:
        ws = [w.strip() for w in r["geez"].replace("።", " ").split("፡") if re.search(pat, w)]
        out.append(f"- {r['unidade']} {' '.join(ws)}: {r['portugues'][:230]}")
    if pat == "ክብር":
        for r in hits:
            out.append(f"  . {r['unidade']}: " + " | ".join(m.group(0) for m in re.finditer(r".{0,18}(glóri|honra).{0,8}", r["portugues"])))
Path(__file__).with_name("busca3.md").write_text("\n".join(out) + "\n", encoding="utf-8")

"""Triagem da releitura (F50): aponta versículos em que palavras pequenas do ge'ez
parecem não ter correspondente no português. Não decide nada; só ordena a leitura.

Uso: python -X utf8 triagem.py CAP_INICIAL CAP_FINAL [rascunho]
Com "rascunho", lê jubileus-NN-primeiro-rascunho.json (calibração); senão, jubileus-NN-dados.json.
Saída: revisao/triagem-CCI-CCF[-rascunho].md e .json
"""
import json, pathlib, re, sys

TRAB = pathlib.Path(__file__).parent.parent
a, b = int(sys.argv[1]), int(sys.argv[2])
rasc = len(sys.argv) > 3 and sys.argv[3] == "rascunho"

def toks(geez):
    return [t for t in re.split(r"[፡።፣፤፥፦\s]+", geez) if t]

def pt_count(pt, palavras):
    s = " " + re.sub(r"[^\wÀ-ÿ\[\]]+", " ", pt.lower()) + " "
    return sum(s.count(f" {p} ") for p in palavras)

# (rótulo, teste no token ge'ez, palavras portuguesas que costumam responder)
REGRAS = [
    ("ወ- e", lambda t: t.startswith("ወ") and len(t) > 2, ["e", "nem", "mas", "então", "ora"]),
    ("እስመ porque", lambda t: t in ("እስመ", "ወእስመ"), ["porque", "pois", "que"]),
    ("ከመ como/que", lambda t: t in ("ከመ", "ወከመ", "በከመ", "ወበከመ"), ["como", "que", "para", "conforme"]),
    ("አላ mas", lambda t: t in ("አላ", "ወአላ"), ["mas", "senão", "porém"]),
    ("እም- de", lambda t: t.startswith(("እም", "ወእም")) and t not in ("እሙንቱ", "ወእሙንቱ", "እማንቱ"), ["de", "da", "do", "das", "dos", "desde", "dentre", "que", "quando", "se"]),
    ("ዲበ sobre", lambda t: t in ("ዲበ", "ወዲበ", "በዲበ"), ["sobre", "em", "contra", "acima", "no", "na"]),
    ("ውስተ em", lambda t: t in ("ውስተ", "ወውስተ"), ["em", "no", "na", "nos", "nas", "para", "dentro", "a", "ao"]),
    ("ኀበ a", lambda t: t in ("ኀበ", "ወኀበ"), ["a", "ao", "à", "para", "junto", "onde", "lugar"]),
    ("-ሂ também", lambda t: t.endswith("ሂ") and len(t) > 2, ["também", "mesmo", "até", "ainda", "e", "nem", "seja"]),
    ("ዳግመ de novo", lambda t: t in ("ዳግመ", "ወዳግመ"), ["novo", "novamente", "segunda"]),
    ("dativo ል-", lambda t: t in ("ሊተ","ለከ","ለኪ","ሎቱ","ላቲ","ለነ","ለክሙ","ሎሙ","ሎን","ወሊተ","ወሎቱ","ወሎሙ"), ["me","mim","te","ti","lhe","lhes","nos","vos","si","para","a","ao","à","aos","às"]),
    ("ወትረ sempre", lambda t: t in ("ወትረ",), ["sempre", "continuamente"]),
]

saida = []
for cap in range(a, b + 1):
    nome = f"jubileus-{cap:02d}-{'primeiro-rascunho' if rasc else 'dados'}.json"
    p = TRAB / nome
    if not p.exists():
        continue
    regs = json.loads(p.read_text(encoding="utf-8"))["registros"]
    for r in regs:
        gz = r.get("geez") or r.get("original") or ""
        pt = r.get("portugues") or r.get("proposta") or ""
        ts = toks(gz)
        falta, pontos = [], 0
        for rot, teste, pals in REGRAS:
            ng = sum(1 for t in ts if teste(t))
            npt = pt_count(pt, pals)
            if ng > npt:
                falta.append(f"{rot}: ge’ez {ng}, pt {npt}")
                pontos += ng - npt
        npal = len(re.findall(r"\w+", pt))
        razao = npal / max(len(ts), 1)
        if razao < 1.3:
            falta.append(f"poucas palavras: {npal} pt para {len(ts)} ge’ez")
            pontos += 2
        if pontos:
            saida.append({"unidade": r["unidade"], "pontos": pontos, "sinais": falta})

saida.sort(key=lambda x: -x["pontos"])
suf = f"{a:02d}-{b:02d}" + ("-rascunho" if rasc else "")
out = TRAB / "revisao"
(out / f"triagem-{suf}.json").write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
linhas = [f"# Triagem {suf}", "", f"{len(saida)} unidades com sinal. Ordem: mais pontos primeiro. Sinal não é erro: é onde ler primeiro.", ""]
linhas += [f"- {s['unidade']} ({s['pontos']}): " + "; ".join(s["sinais"]) for s in saida]
(out / f"triagem-{suf}.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print(len(saida), "unidades com sinal")

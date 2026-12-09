# Confere: português e nota de cada registro estão no Markdown do capítulo e no HTML de estudo;
# nenhum travessão longo; as trocas de termos-aplicados.json estão no português gerado.
import json, html, re
from pathlib import Path
B = Path(r"C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada")
W = B / "_trabalho"
H = html.unescape((B / "jubileus-leitura.html").read_text(encoding="utf-8"))
F = html.unescape((B / "jubileus-leitura-fluida.html").read_text(encoding="utf-8"))
falhas, n = [], 0
for p in sorted(W.glob("jubileus-??-dados.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    md = (B / f"jubileus-{d['capitulo']:02}.md").read_text(encoding="utf-8")
    for r in d["registros"]:
        n += 1
        for campo in ("portugues", "nota"):
            t = r[campo]
            if t not in md: falhas.append(f"{r['unidade']} {campo} fora do md")
            if t not in H and re.sub(r"<[^>]+>", "", t) not in re.sub(r"<[^>]+>", "", H): falhas.append(f"{r['unidade']} {campo} fora do html")
            if "\u2014" in t: falhas.append(f"{r['unidade']} {campo} travessão")
log = json.loads((W / "revisao" / "termos-aplicados.json").read_text(encoding="utf-8"))
semfluida = [x["unidade"] for x in log if x["campo"] == "portugues" and x["depois"].split()[-1].strip("[].,;") not in F]
out = {"registros": n, "falhas": falhas, "trocas": len(log), "trocas_sem_ultima_palavra_na_fluida": semfluida}
(W / "revisao" / "verificacao-b.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(n, "registros;", len(falhas), "falhas;", len(semfluida), "trocas a olhar na fluida")

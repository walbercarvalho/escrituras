"""Etapa 12, parte 2: correspondência entre dados, Markdown, estudo, leitor e REVISAO-PENDENTE."""
import json, re, html, pathlib
R = pathlib.Path("C:/Claude/Projetos/Escrituras"); B = R / "05-traducao/enoque/01-geez-dillmann"; W = B / "_trabalho"
est = (B / "enoque-leitura.html").read_text(encoding="utf-8")
lei = (B / "enoque-leitura-fluida.html").read_text(encoding="utf-8")
rev = (R / "REVISAO-PENDENTE.md").read_text(encoding="utf-8")
o = []; P = o.append
ESTXT = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", est)))
ids = set(re.findall(r"^\| (geez-\d+-\d+[a-z]?) \|", rev, re.M))
links = re.findall(r"\]\((05-traducao/enoque/01-geez-dillmann/enoque-(\d+)\.md)#([\w-]+)\)", rev)
duv = []; falta_arq = []; anc = []; estudo = []; nv = 0
for c in range(1, 109):
    d = json.loads((W / f"cap{c:02d}/dados.json").read_text(encoding="utf-8"))
    md = (B / f"enoque-{c:02d}.md").read_text(encoding="utf-8")
    for f in ["analise.md", "dados.json", "primeiro-rascunho.json", "leitor-independente.md", "leitor-decisoes.json"]:
        if not (W / f"cap{c:02d}" / f).exists(): falta_arq.append(f"cap{c:02d}/{f}")
    for v, x in d["versiculos"].items():
        nv += 1
        if x["pt"] not in md: P(f"MD sem o português de {c}:{v}")
        if re.sub(r"\s+", " ", x["pt"]) not in ESTXT: estudo.append(f"{c}:{v}")
        if "[?]" in x["pt"]:
            duv.append((c, v))
    for a in re.findall(r"\]\(#([\w-]+)\)", md):
        if not re.search(r'(id="' + re.escape(a) + r'"|<a id="' + re.escape(a) + r'")', md) and f"{{#{a}}}" not in md:
            anc.append(f"{c}: #{a}")
P(f"versículos nos dados: {nv}")
P(f"arquivos de trabalho faltando: {len(falta_arq)} {falta_arq}")
P(f"âncoras de nota sem destino no Markdown: {len(anc)} {anc[:10]}")
P(f"versículos não achados no HTML de estudo: {len(estudo)} {estudo[:10]}")
sem = [f"{c}:{v}" for c, v in duv if not any(re.match(rf"geez-0*{c}-0*{int(v)}[a-z]?$", i) for i in ids)]
P(f"versículos com [?]: {len(duv)}; sem entrada geez-CC-VV em REVISAO-PENDENTE: {len(sem)} {sem}")
bad = []
for path, c, a in links:
    md = (R / path).read_text(encoding="utf-8")
    if not re.search(r'id="' + re.escape(a) + '"', md): bad.append(f"{c}#{a}")
P(f"links de REVISAO-PENDENTE para enoque: {len(links)}; sem âncora: {len(bad)} {bad[:10]}")
P(f"capítulos no leitor: {len(re.findall(r'<section class=\"cap\"', lei))}; no estudo: {len(set(re.findall(r'id=\"capitulo-(\d+)\"', est)))}")
P(f"travessão longo nos Markdown: {sum((B / f'enoque-{c:02d}.md').read_text(encoding='utf-8').count(chr(0x2014)) for c in range(1, 109))}")
pathlib.Path(__file__).parent.joinpath("relatorio-correspondencia.txt").write_text("\n".join(o) + "\n", encoding="utf-8"); print("\n".join(o))

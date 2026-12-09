"""Gera a cópia HTML de leitura de 1QapGen ar a partir dos dados de cada coluna."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "05-traducao/mar-morto/02-genesis-apocrifo"
ORDER = ("I","II","V","VI","VII","X","XI","XII","XIII","XIV","XV","XVI","XVII","XIX","XX","XXI","XXII")
COLUMNS = tuple(c for c in ORDER if (BOOK / "_trabalho" / f"1qapgen-coluna-{c}-dados.json").is_file()
                and json.loads((BOOK / "_trabalho" / f"1qapgen-coluna-{c}-dados.json").read_text(encoding="utf-8")).get("estado","").startswith("rascunho conferido"))



def escaped(text):
    return html.escape(str(text)).replace("\n", "<br>\n")


def generate():
    data = [json.loads((BOOK / "_trabalho" / f"1qapgen-coluna-{c}-dados.json").read_text(encoding="utf-8")) for c in COLUMNS]
    parts = ["""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gênesis Apócrifo: 1QapGen ar I a IX</title>
<style>
:root {color-scheme: light; font-family: Georgia, "Times New Roman", serif; color: #26231e; background: #faf8f3}
* {box-sizing: border-box}
body {max-width: 54rem; margin: auto; padding: 2rem 1.4rem 5rem; font-size: 1.22rem; line-height: 1.7}
a {color: #315f72; text-underline-offset: .2em}
h1,h2,h3 {line-height: 1.25}
h1 {font-size: 2.3rem; margin-bottom: .6rem}
h2 {font-size: 1.85rem; margin-top: 3rem}
h3 {font-size: 1.1rem; margin-bottom: .4rem}
header {border-bottom: 1px solid #d4cabb; padding-bottom: 1.5rem}
.status,.source,.conventions {font: .96rem/1.6 system-ui, sans-serif}
.status {padding: .8rem 1rem; border-left: 4px solid #987736; background: #f1e9d9}
nav {display: flex; flex-wrap: wrap; gap: .5rem; margin: 1rem 0}
nav a {padding: .25rem .75rem; border: 1px solid #c9c0b1; border-radius: .3rem}
.unit {padding: .9rem 0 1.3rem; border-bottom: 1px solid #ddd5c8; break-inside: avoid}
.original {font-family: "Times New Roman", "David", serif; font-size: 1.5rem; line-height: 1.8; margin: .3rem 0 .7rem; text-align: right}
.translation {margin: .3rem 0}
.doubt {background: #ffe4a3; color: #503b07; border-radius: .2em; white-space: nowrap}
.notes {font-size: 1rem; line-height: 1.65}
.notes article {margin: 1.3rem 0}
.notes h3 {font-family: system-ui, sans-serif; font-size: .95rem}
.notes p {margin-top: .4rem}
.top {font: .9rem system-ui, sans-serif}
:target {scroll-margin-top: 1rem}
@media (max-width: 600px) {body {padding: 1rem .9rem 3rem; font-size: 1.1rem} h1 {font-size: 1.85rem} .original {font-size: 1.4rem}}
@media print {body {max-width: none; background: white; color: black; font-size: 11pt; padding: 0} nav,.top {display: none} h2 {break-before: page} .original {font-size: 14pt} .doubt {background: none; font-weight: bold} a {color: inherit}}
</style>
</head>
<body>
<header id="inicio">
<p class="source">Projeto Escrituras · versão de leitura · 09/12/2026</p>
<h1>Gênesis Apócrifo</h1>
<p>Testemunho 1QapGen ar · colunas I a IX</p>
<p class="status"><strong>Rascunho: revisão parcial.</strong> Colunas revistas em 09/12/2026: I, II, V, VI, VII, X, XI, XII, XIII, XIV, XV, XVI, XVII, XIX, XX, XXI, XXII. As demais colunas e o apêndice aguardam esta revisão. Aprovação filológica de Walber e dúvidas assinaladas pendentes.</p>
<p>Original aramaico acima do português, com a numeração de coluna e linha do manuscrito. As notas ficam ao fim de cada coluna.</p>
<p class="conventions"><strong>Convenções:</strong> [...] indica lacuna; [palavras], restauração editorial ou suplemento português, distinguido nas notas; <span class="doubt">[?]</span>, dúvida para revisão. Cancelamentos e sinais editoriais do original são explicados nas notas. A numeração conserva intervalos de lacuna e vestígios sem palavras traduzíveis. As colunas III, IV, VIII, IX e XVIII não têm unidade própria nesta seção da edição. Esta página reúne as 17 colunas principais disponíveis nesta edição e o apêndice fragmentário 1Q20. A cobertura do texto disponível está concluída em rascunho; o original perdido não foi reconstruído.</p>
<nav aria-label="Escolher coluna">"""]
    parts.extend(f'<a href="#coluna-{c}">Coluna {c}</a>' for c in COLUMNS)
    parts.append("</nav></header><main>")
    for c, d in zip(COLUMNS, data):
        printed = d.get("paginas_impressas", [d.get("pagina_impressa")])
        pdf = d.get("paginas_pdf", [d.get("pagina_pdf")])
        parts.append(f'<section aria-labelledby="coluna-{c}"><h2 id="coluna-{c}">Coluna {c}</h2>')
        parts.append(f'<p class="source">Texto-base: transcrição aramaica de 1QapGen ar na Study Edition, segunda edição, 1999. Páginas impressas {escaped(", ".join(map(str, printed)))}; páginas {escaped(", ".join(map(str, pdf)))} do PDF.</p>')
        parts.append(f'<p class="top"><a href="#notas-{c}">Notas desta coluna</a> · <a href="#inicio">Escolher outra coluna</a></p>')
        for row in d["linhas"]:
            n = escaped(row["numero"])
            original = escaped(row["original"])
            translation = escaped(row["portugues"]).replace("[?]", '<span class="doubt" title="Dúvida para revisão futura">[?]</span>')
            parts.append(f'<article class="unit" id="linha-{c}-{n}"><h3>{c},{n}</h3><p class="original" lang="arc" dir="rtl">{original}</p><p class="translation" lang="pt-BR" dir="ltr">{translation}</p></article>')
        parts.append(f'<section class="notes" aria-labelledby="notas-{c}"><h2 id="notas-{c}">Notas da coluna {c}</h2>')
        for number, note in enumerate(d["notas"], 1):
            note_id = note.get("id", f"N{number}")
            title = note.get("titulo", note_id + " · " + note.get("linhas", c))
            parts.append(f'<article id="nota-{c}-{escaped(note_id)}"><h3>{escaped(title)}</h3><p>{escaped(note["texto"])}</p></article>')
        parts.append(f'</section><p class="top"><a href="#inicio">Voltar às colunas</a></p></section>')
    appendix = BOOK / "_trabalho" / "1q20-fragmentos-dados.json"
    if appendix.is_file():
        a = json.loads(appendix.read_text(encoding="utf-8"))
        parts.append('<section aria-labelledby="apendice-1q20"><h2 id="apendice-1q20">Apêndice: fragmentos 1Q20</h2>')
        parts.append('<p class="source">A própria edição identifica 1Q20 como 1QapGen ar. Fragmentos conservados separadamente, sem encaixe demonstrado nas colunas. Fonte: p. 26 / PDF 51.</p>')
        for u in a["unidades"]:
            f = u["fragmento"]
            parts.append(f'<h3>Fragmento {escaped(f)}</h3>')
            for row in u["linhas"]:
                n = escaped(row["numero"])
                original = escaped(row["original"])
                translation = escaped(row["portugues"]).replace("[?]", '<span class="doubt" title="Dúvida para revisão futura">[?]</span>')
                parts.append(f'<article class="unit" id="linha-1Q20-{f}-{n}"><h3>{f},{n}</h3><p class="original" lang="arc" dir="rtl">{original}</p><p class="translation" lang="pt-BR" dir="ltr">{translation}</p></article>')
        parts.append('<section class="notes" aria-labelledby="notas-1q20"><h2 id="notas-1q20">Notas do apêndice</h2>')
        for note in a["notas"]:
            parts.append(f'<article id="nota-1Q20-{escaped(note["id"])}"><h3>{escaped(note["id"] + " · " + note["linhas"])}</h3><p>{escaped(note["texto"])}</p></article>')
        parts.append('</section><p class="top"><a href="#inicio">Voltar às colunas</a></p></section>')
        parts.insert(parts.index("</nav></header><main>"), '<a href="#apendice-1q20">Apêndice 1Q20</a>')
    parts.append('<p class="source"><a href="balanco.md">Balanço e limites desta tradução</a></p>')
    parts.append("</main></body></html>\n")
    output = BOOK / "1qapgen-leitura.html"
    rendered = "\n".join(parts)
    rendered = rendered.replace("I a IX", f"I a {COLUMNS[-1]}")
    count = sum(bool(re.search("[\u05d0-\u05ea]", row["original"])) for d in data for row in d["linhas"])
    rendered = rendered.replace("235 linhas textuais", f"{count} linhas textuais")
    output.write_text(rendered, encoding="utf-8", newline="\n")
    return output


if __name__ == "__main__":
    path = generate()
    print(path.relative_to(ROOT))

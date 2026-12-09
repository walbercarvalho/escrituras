"""Duas retificações da transcrição de Jubileus 3 achadas na revisão F49 (lote 1-5).
Conferidas na imagem do impresso CSCO510 p.19/PDF36 por dois leitores (leitor do capítulo e sessão principal).
Altera o ge'ez de trabalho (original.json, dados.json, pendências) e acrescenta o registro às retificações.
O original recebido em 01-fontes e jubileus-03-original-recebido.json não mudam.
"""
import json, pathlib, sys

TRAB = pathlib.Path(__file__).parent.parent.parent
TROCAS = [
    {"unidade": "3:19", "recebido": "ዕለተ ፡ ትበልዑ ፡ ይትረኀው", "trabalho": "ዕለተ ፡ ትበልዑ ፡ እምኔሁ ፡ ይትረኀው",
     "fonte": "CSCO510 p.19/PDF36, linha 7, imagem ampliada; lema do aparato da mesma página: እምኔሁ] + ከመ 58",
     "motivo": "Palavra do impresso omitida na transcrição e não achada na releitura de 08/12/2026. Mesma grafia de እምኔሁ em 3:18, linhas 2 e 4 da mesma página.",
     "limite": "Apenas arquivos de trabalho alterados; original recebido preservado. Revisão F49, 09/12/2026."},
    {"unidade": "3:23", "recebido": "ወተምዕዎ ፡ ለዓለም", "trabalho": "ወተምዕዖ ፡ ለዓለም",
     "fonte": "CSCO510 p.19/PDF36, linha 15, imagem ampliada; lema do aparato da mesma página: ተምዕዖ]ተምዓ 58",
     "motivo": "O último sinal é ዖ (ʿo), sufixo -o de tamaʿʿa, e não ዎ (wo). O português não muda.",
     "limite": "Apenas arquivos de trabalho alterados; original recebido preservado. Revisão F49, 09/12/2026."},
]

def trocar(texto, t, onde):
    n = texto.count(t["recebido"])
    if n != 1:
        sys.exit(f"{t['unidade']} {onde}: {n} ocorrências")
    return texto.replace(t["recebido"], t["trabalho"])

orig_p = TRAB / "jubileus-03-original.json"
dados_p = TRAB / "jubileus-03-dados.json"
pend_p = TRAB / "jubileus-03-pendencias.json"
ret_p = TRAB / "jubileus-03-retificacoes-transcricao.json"
orig = json.loads(orig_p.read_text(encoding="utf-8"))
dados = json.loads(dados_p.read_text(encoding="utf-8"))
pend = json.loads(pend_p.read_text(encoding="utf-8"))
ret = json.loads(ret_p.read_text(encoding="utf-8"))

for t in TROCAS:
    for r in orig:
        if r["unidade"] == t["unidade"]:
            r["geez"] = trocar(r["geez"], t, "original")
    for r in dados["registros"]:
        if r["unidade"] == t["unidade"]:
            r["geez"] = trocar(r["geez"], t, "dados")
    for r in pend:
        if r["unidade"] == t["unidade"] and t["recebido"] in r.get("original", ""):
            r["original"] = r["original"].replace(t["recebido"], t["trabalho"])
    ret.append(t)

for p, o in ((orig_p, orig), (dados_p, dados), (pend_p, pend), (ret_p, ret)):
    p.write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("2 retificações gravadas")

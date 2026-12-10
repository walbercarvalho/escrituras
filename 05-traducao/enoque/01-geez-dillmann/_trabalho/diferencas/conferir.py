# Etapa 4 do plano de 1 Enoque em ge'ez: as 97 diferenças de letra entre HaCohen e LET (Jerabek),
# conferidas nas imagens de Dillmann 1851. Gera registro.json e registro.md nesta pasta.
# Os arquivos de 01-fontes não são alterados. A leitura de cada caso foi feita a olho na imagem;
# aqui ficam só o resultado e o meio de reproduzir o recorte (página do PDF e faixa vertical).
import io, re, html, glob, difflib, json, bisect, os, sys

R = r"C:/Claude/Projetos/Escrituras/"
F = R + "01-fontes/geez-enoque/"
AQUI = os.path.dirname(os.path.abspath(__file__))
PONT = "፡።፣፤፥፦፧፨"


def g(s):
    return re.sub(r"[^\u1200-\u135f]", "", html.unescape(re.sub(r"<[^>]+>", " ", s)))


def diferencas():
    """As diferenças de letra (U+1200-U+135F) entre LET e HaCohen, na ordem do livro."""
    out = []
    for f in glob.glob(F + "let-jerabek/Book_*_g*.html"):
        n = int(re.search(r"_g[iv]+(\d+)\.html$", f).group(1))
        t = io.open(f, encoding="utf-8").read()
        body = re.sub(r"(?is)<h3>.*?</h3>", "", re.split(r"(?i)<body[^>]*>", t)[-1])
        lt = g(re.sub(r"<b>\s*\d+\s*</b>", "", body))
        raw = io.open(F + "hacohen-dillmann-1851/henoch-%03d-geez.txt" % n, encoding="utf-8").read()
        idx = [i for i, c in enumerate(raw) if "\u1200" <= c <= "\u135f"]
        hc = "".join(raw[i] for i in idx)
        starts = [m.start() for m in re.finditer(r"[^\s%s]+" % PONT, raw)]
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, lt, hc, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            ini = idx[j1] if j1 < len(idx) else len(raw)
            fim = idx[j2 - 1] + 1 if j2 > j1 else ini
            w = bisect.bisect_right(starts, ini) - 1
            a, b = starts[max(w - 4, 0)], (starts[w + 5] if w + 5 < len(starts) else len(raw))
            ctx = raw[a:ini] + "⟦" + raw[ini:fim] + "⟧" + raw[fim:b]
            out.append(dict(cap=n, hc_ini=ini, hc_fim=fim, hacohen=raw[ini:fim], let=lt[i1:i2],
                            contexto=re.sub(r"\s+", " ", ctx)))
    out.sort(key=lambda d: (d["cap"], d["hc_ini"]))
    for k, d in enumerate(out, 1):
        d["id"] = "D%02d" % k
    return out


# Leitura de Dillmann 1851 em cada caso: L = a impressão traz a forma da LET; H = a de HaCohen.
IMP = {}
for k in (1, 7, 8, 9, 10, 11, 28, 29, 30, 31, 33, 34, 38, 43, 44, 57, 80, 83, 85, 86, 87, 89, 90, 91, 92, 93, 94, 95, 96, 97):
    IMP[k] = ("L", "negação", "a impressão traz ኢ (negação); HaCohen trocou por እ, o que desfaz o sentido negativo")
for k in (12, 14, 15, 16, 18, 20, 45, 46, 47, 48, 58, 61, 63, 66, 67, 68, 82):
    IMP[k] = ("L", "ኀዋኅወ", "a impressão traz ወ no fim da palavra; nas mesmas páginas Dillmann imprime também ኀዋኅው em outros lugares, e ali as duas transcrições concordam")
for k in (13, 17, 19, 21, 49, 59, 60, 62, 64, 65):
    IMP[k] = ("L", "ርኅዋ-", "a impressão traz ኅ seguido de ዋ, duas letras; HaCohen fundiu em ኋ")
for k in (24, 25, 26, 27, 35, 36, 40, 41, 42, 50, 51, 52, 53, 54, 55, 84, 88):
    IMP[k] = ("L", "ምሕዋር-", "a impressão traz ሕ seguido de ዋ, duas letras; HaCohen fundiu em ኋ")
for k in (37, 77):
    IMP[k] = ("L", "-ኅዉ", "a impressão traz ኅ seguido de ዉ; HaCohen fundiu em ኍ")
for k in (70, 71, 73, 74, 76, 78, 79, 81):
    IMP[k] = ("L", "ህ/ሕ", "a impressão traz letra da série ሀ; HaCohen pôs ሕ. Em 89:39 a mesma linha impressa tem ይመርሕዎሙ com ሕ e, logo adiante, ወመርህዎሙ com ህ")
IMP[39] = ("L", "nome", "a impressão traz ኢዜዜኤል, com ኢ; o aparato (PDF 135) registra as formas dos códices A, B, D, E para este nome")
for k in (2, 3, 4, 5, 6):
    IMP[k] = ("H", "rótulo", "a impressão não tem letra aí (PDF 8 e 9); as letras da LET são rótulos de subdivisão de 5:6")
IMP[22] = ("H", "cabeçalho", "ክፍል é a palavra do cabeçalho de capítulo (ክፍል ፡ ፴፯ ።), que Dillmann imprime em todos os capítulos; não pertence ao versículo")
IMP[23] = ("H", "única", "a impressão traz እምእለ; a LET perdeu o እ")
IMP[56] = ("H", "única", "a impressão traz መዋዕለ; a forma da LET (ም አዋዕለ, com espaço) é erro de digitação")
IMP[69] = ("H", "única", "a impressão traz ወይከውን; a LET tem ውአይከውን")
IMP[72] = ("H", "única", "a impressão traz ኵሉ no alto do PDF 76; a LET tem ክዉሉ")
IMP[32] = ("N", "única", "a impressão traz ወበህየ (ወ no fim da linha, PDF 34); HaCohen omitiu o ወ e a LET pôs አ. O aparato (PDF 130) confirma: 'V. 2. ab. B: በህየ sine ወ', isto é, só o códice B lê sem ወ")
IMP[75] = ("?", "única", "a letra antes de ለት, ampliada, não ficou segura entre ዕ e ዐ; o aparato (PDF 141-142) não traz lema para ela; o Lexicon de Dillmann (PDF 499-502, cols. 949-956, início da letra ዐ) não registra ዕለት nem ዐለት nessas colunas")


def forma(d, r):
    if r == "L":
        return d["let"]
    if r == "H":
        return d["hacohen"]
    if r == "N":
        return "ወ"
    return d["hacohen"]


def principal():
    sys.stdout.reconfigure(encoding="utf-8")
    pag = json.load(io.open(os.path.join(AQUI, "paginas-recorte.json"), encoding="utf-8"))
    regs = []
    for d in diferencas():
        k = int(d["id"][1:])
        r, classe, motivo = IMP[k]
        p = pag[d["id"]]
        regs.append(dict(id=d["id"], cap=d["cap"], verso_aprox=p["verso_aprox"], pdf=p["pdf"], impresso=p["pdf"] - 6,
                         recorte_pdf=p["recorte"], classe=classe,
                         hacohen=d["hacohen"], let=d["let"], forma_trabalho=forma(d, r),
                         decide={"L": "LET", "H": "HaCohen", "N": "nenhuma das duas", "?": "dúvida: fica HaCohen"}[r],
                         motivo=motivo, hc_ini=d["hc_ini"], hc_fim=d["hc_fim"], contexto_hacohen=d["contexto"]))
    assert len(regs) == 97
    json.dump(regs, io.open(os.path.join(AQUI, "registro.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    c = Counter(x["decide"] for x in regs)
    print(dict(c))
    md = [CABECA.format(**{"L": c["LET"], "H": c["HaCohen"]}),
          "| Id | Cap.:vers. (aprox.) | PDF / impresso | HaCohen | LET | Forma de trabalho | Decide | Classe |",
          "|---|---|---|---|---|---|---|---|"]
    for x in regs:
        md.append("| %s | %d:%s | %d / %d | %s | %s | %s | %s | %s |" % (
            x["id"], x["cap"], x["verso_aprox"], x["pdf"], x["impresso"], x["hacohen"] or "(nada)",
            x["let"] or "(nada)", x["forma_trabalho"] or "(nada)", x["decide"], x["classe"]))
    md.append(RODAPE)
    io.open(os.path.join(AQUI, "registro.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    return regs


CABECA = """# 1 Enoque em ge'ez: as 97 diferenças entre HaCohen e LET, conferidas em Dillmann 1851

Etapa 4 do plano. Data: 10/12/2026. Estado: conferido na imagem; aprovação de Walber pendente.

## O que foi feito

- As duas transcrições recebidas (HaCohen e LET de Jerabek) foram comparadas letra a letra, só no bloco ge'ez (U+1200 a U+135F). Saíram 97 diferenças.
- Cada uma foi localizada na página de Dillmann 1851 ("Liber Henoch aethiopice", PDF de 158 páginas; página impressa = PDF menos 6) e lida na imagem ampliada. A faixa da página usada em cada caso está em registro.json (`recorte_pdf`: página, topo e base em pontos).
- Nos casos em que a leitura ficou duvidosa ou nenhuma das transcrições batia com a imagem, a página foi ampliada mais uma vez, o aparato de Dillmann ("Annotationes", PDF 117 a 155) foi aberto no capítulo, e no caso D75 o Lexicon de Dillmann (1865) foi aberto na letra ዐ.
- Os arquivos de 01-fontes não foram alterados (F37). A forma de trabalho vale para o texto de trabalho do livro, que será montado a partir de HaCohen com estas trocas.

## Resultado

- {L} casos: a impressão traz a forma da LET. HaCohen erra sempre do mesmo modo: troca ኢ (negação) por እ, funde duas letras numa letra labializada (ኅ+ዋ em ኋ, ሕ+ዋ em ኋ, ኅ+ዉ em ኍ), troca ወ final por ው em ኀዋኅወ e troca ህ por ሕ.
- {H} casos: a impressão traz a forma de HaCohen. Cinco são rótulos de subdivisão que a LET acrescenta em 5:6, um é a palavra ክፍል do cabeçalho do capítulo 37, e quatro são erros de digitação da LET (D23, D56, D69, D72).
- 1 caso (D32, 52:2): nenhuma das duas. A impressão traz ወበህየ; HaCohen omitiu o ወ e a LET pôs አ. O aparato confirma a leitura com ወ.
- 1 caso (D75, 82:18): dúvida. A letra antes de ለት não ficou segura entre ዕ e ዐ. Fica a forma de HaCohen (ዕለት), com nota e entrada em REVISAO-PENDENTE.md.

A classe que mais pesa para a tradução é a negação: em 30 lugares o texto de HaCohen, se usado sem correção, diria o contrário do que Dillmann imprimiu (por exemplo 21:7, "não pude ver", e 99:14, "não haverá para eles descanso").

## Achados fora das 97

As duas transcrições também erram juntas em alguns lugares, porque onde concordam a comparação não acusa nada. Vistos de passagem nesta conferência:

- 40:2: as duas têm ርኢኢኩ; a impressão (PDF 28) traz ርኢኩ, e o aparato (PDF 127) dá o lema ርኢኩ. Forma de trabalho: ርኢኩ.
- 72:35 (PDF 67), 74:1 (PDF 68) e 74:7 (PDF 68): as duas têm ወምሕዋሩ/ወምኋሩ, ምሕዋሮ/ምኋሮ e ሰብዐ; na imagem a vogal final ou a do meio pode ser outra (ወምሕዋረ, ምሕዋር, ሰቡዐ). A leitura não ficou segura. Ficam as formas recebidas, a conferir quando o capítulo for traduzido.

Lição: a concordância entre HaCohen e LET não prova a leitura. Cada capítulo continua a ser lido contra a imagem antes da tradução.

## Limites

- A leitura de cada caso foi feita a olho na imagem da digitalização do Google; não há camada de texto ge'ez no PDF.
- O aparato foi aberto só nos casos D32, D39, D75 e no achado de 40:2. O Lexicon, só em D75. Nas classes repetidas a imagem bastou, porque a diferença é de letra inteira (ኢ e እ, uma letra ou duas) e a mesma forma se repete com clareza em várias páginas.
- O versículo indicado é aproximado: vem do mapa de versículos da etapa 3, ainda em andamento.

## Tabela
"""

RODAPE = """
Classes: negação (ኢ e እ); ኀዋኅወ (ወ final); ርኅዋ- e ምሕዋር- (duas letras ou uma labializada); -ኅዉ; ህ/ሕ; nome (ኢዜዜኤል); rótulo; cabeçalho; única.

Arquivos: registro.json (os mesmos dados, com a posição no TXT de HaCohen, `hc_ini` e `hc_fim`, e o contexto); conferir.py (gera os dois registros); paginas-recorte.json (página e faixa de cada caso).
"""


if __name__ == "__main__":
    principal()

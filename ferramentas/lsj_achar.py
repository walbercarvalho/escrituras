"""Acha verbetes do léxico grego Liddell-Scott-Jones (Perseus, 03-dicionarios/lsj-perseus, F120).

Uso: python -I ferramentas/lsj_achar.py saida.txt lema [lema ...]

O lema vai em letras gregas, com ou sem acentos (χώρημα ou χωρημα). A busca ignora acentos e
espíritos. Para cada verbete achado grava: lema pedido, arquivo, identificador do verbete (id) e o
texto do verbete sem as marcas XML. O grego dentro do verbete fica em Beta Code, como no arquivo
(a b g d e z h q i k l m n c o p r s t u f x y w; / \\ = acentos, ) ( espíritos, | iota subscrito).
No fim, os lemas não achados. Nada vai para o terminal além da contagem (o terminal do Windows
corrompe o grego); leia o arquivo de saída.
"""
import sys, os, re, glob, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, "03-dicionarios", "lsj-perseus")
BETA = dict(zip("αβγδεζηθικλμνξοπρστυφχψω", "abgdezhqiklmncoprstufxyw"))
BETA["ς"] = "s"


def chave(grego):
    s = unicodedata.normalize("NFD", grego.lower())
    return "".join(BETA[c] for c in s if c in BETA)


def limpa_chave(k):
    return re.sub(r"[^a-z]", "", k.lower())


def texto(xml):
    t = re.sub(r"<[^>]+>", "", xml)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return re.sub(r"\s+", " ", t).strip()


def main():
    saida, lemas = sys.argv[1], sys.argv[2:]
    alvo = {}
    for l in lemas:
        alvo.setdefault(chave(l), []).append(l)
    achados, out = set(), []
    verbete = re.compile(r'<entryFree\b[^>]*\bid="([^"]+)"[^>]*\bkey="([^"]+)"[^>]*>.*?</entryFree>', re.S)
    for arq in sorted(glob.glob(os.path.join(PASTA, "grc.lsj.perseus-eng*.xml")),
                      key=lambda p: int(re.search(r"eng(\d+)", p).group(1))):
        dados = open(arq, encoding="utf-8").read()
        for m in verbete.finditer(dados):
            k = limpa_chave(m.group(2))
            if k in alvo:
                achados.add(k)
                out.append("%s\t%s\t%s\tchave %s\n%s\n" % (", ".join(alvo[k]), os.path.basename(arq), m.group(1), m.group(2), texto(m.group(0))))
    faltam = [l for k, ls in alvo.items() if k not in achados for l in ls]
    out.append("NAO ACHADOS: " + " ".join(faltam))
    open(saida, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(len(achados), "de", len(alvo))


main()

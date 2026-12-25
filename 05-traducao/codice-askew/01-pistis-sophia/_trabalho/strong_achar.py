# Acha verbetes do Strong grego (edicao AGES 1997, camada de texto em codificacao de fonte).
# Uso: python strong_achar.py saida.txt forma [forma ...]
# forma = lema grego em letras latinas da codificacao do PDF, sem acentos nem espiritos
# (a b g d e z h q i k l m n x o p r s/v t u f c y w), ex.: musthrion, topov, aiwn.
import sys, glob, re
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
arq = glob.glob(r"C:/Claude/Projetos/Escrituras/03-dicionarios/*Strong*")[0]
d = pymupdf.open(arq)
def limpa(s):
    return re.sub(r"[^a-z]", "", s.replace("J", "").replace("j", ""))
alvos = set(sys.argv[2:])
out = []
achados = set()
cab = re.compile(r"\((\d+)\) ([^,\n]{1,40}), \u2014 ")
for i in range(d.page_count):
    t = d[i].get_text()
    ms = list(cab.finditer(t))
    for k, m in enumerate(ms):
        f = limpa(m.group(2))
        if f in alvos:
            fim = ms[k + 1].start() if k + 1 < len(ms) else min(len(t), m.start() + 900)
            out.append("%s\tStrong %s\tPDF %d\t%s" % (f, m.group(1), i + 1, t[m.start():fim].replace("\n", " ")))
            achados.add(f)
out.append("NAO ACHADOS: " + " ".join(sorted(alvos - achados)))
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
print(len(achados), len(alvos))

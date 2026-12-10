import sys,re
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
pdf=fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/James C VanderKam The Book of Jubilees A Critical Text.pdf")
for v in sys.argv[1:]:
    hits=[]
    for p in range(17,290):
        t=pdf[p].get_text()
        i=t.find(v+" ")
        if i>=0 and i < len(t)*0.7: hits.append(p+1)
    print(v,hits[:6])

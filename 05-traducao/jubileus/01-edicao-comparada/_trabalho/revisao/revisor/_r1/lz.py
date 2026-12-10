import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
pdf=fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf")
out=open("lz.txt","w",encoding="utf-8")
for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
    t=pdf[p-1].get_text()
    out.write("=== PDF%d: %s\n"%(p,t[:120].replace("\n"," | ")))
    for w in sys.argv[3:]:
        i=t.find(w)
        while i>=0:
            out.write("   [%s] %s\n"%(w,t[max(0,i-80):i+300].replace("\n"," ")))
            i=t.find(w,i+1)

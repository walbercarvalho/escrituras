import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import fitz
pdf=fitz.open(r"C:/Claude/Projetos/Escrituras/01-fontes/jubileus-diversos/James C VanderKam The Book of Jubilees A Critical Text.pdf")
# args: verso:pdf:altura
for a in sys.argv[1:]:
    v,p,h=a.rsplit("/",2); p=int(p); h=float(h)
    pg=pdf[p-1]; r=pg.rect
    hs=[x for x in pg.search_for(v) if x.y0 < r.height*0.75]
    if not hs: print(v,p,"nao achou"); continue
    y=min(x.y0 for x in hs)
    clip=fitz.Rect(r.x0,max(r.y0,y-22),r.x1,min(r.y1,y+h))
    nome="v-%s-PDF%d.png"%(v.replace(":","_"),p)
    pg.get_pixmap(matrix=fitz.Matrix(2.4,2.4),clip=clip).save(nome)
    print(nome,round(y),round(r.height))

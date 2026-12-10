import json,sys,re,io
T=r"C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada/_trabalho/"
out=io.open(T+"revisao/revisor/_r1/q.txt","w",encoding="utf-8")
allr=[]
for n in range(1,51):
    dd=json.load(open(T+"jubileus-%02d-dados.json"%n,encoding="utf-8"))
    allr+=dd["registros"]
lim=int(sys.argv[1])
for p in sys.argv[2:]:
    campo,pat=p.split("|",1)
    out.write("\n== "+p+"\n");c=0
    for r in allr:
        s=r.get(campo) or ""
        m=re.search(pat,s)
        if m:
            c+=1
            if c<=lim:
                i=m.start()
                out.write(" %s  ...%s...\n"%(r["unidade"],s[max(0,i-60):i+90]))
                if campo=="geez": out.write("      PT: %s\n"%r["portugues"][:400])
    out.write(" total %d\n"%c)
out.close()

import json,sys,re,io
T=r"C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada/_trabalho/"
out=io.open(T+"revisao/revisor/_r1/ver.txt","w",encoding="utf-8")
d=json.load(open(T+"jubileus-15-dados.json",encoding="utf-8"))
out.write(str(type(d))+"\n")
if isinstance(d,dict):
    out.write(str(list(d.keys()))+"\n")
    for k,v in d.items():
        if isinstance(v,list) and len(v)>10: out.write(k+" "+json.dumps(v[10],ensure_ascii=False)[:3000]+"\n")
else:
    out.write(json.dumps(d[10],ensure_ascii=False)[:3000]+"\n")
# buscas
allr=[]
for n in range(1,51):
    dd=json.load(open(T+"jubileus-%02d-dados.json"%n,encoding="utf-8"))
    L=dd["registros"]
    for r in L: allr.append((n,r))
out.write("campos: "+str(list(allr[0][1].keys()))+"\n")
def g(pat,campo="portugues",lim=12):
    out.write("\n== "+pat+" ["+campo+"]\n");c=0
    for n,r in allr:
        s=r.get(campo) or ""
        if re.search(pat,s):
            c+=1
            if c<=lim:
                i=re.search(pat,s).start()
                out.write(" %s:%s  ...%s...\n"%(n,r.get("versiculo",r.get("v","?")),s[max(0,i-70):i+110]))
    out.write(" total %d\n"%c)
for p in sys.argv[1:]:
    if "|" in p and p.split("|")[0] in ("original","portugues","nota"): g(p.split("|",1)[1],p.split("|")[0])
    else: g(p)
out.close()

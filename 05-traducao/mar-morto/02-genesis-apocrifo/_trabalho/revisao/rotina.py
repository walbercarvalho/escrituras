"""Operações de arquivo da revisão; as escolhas linguísticas ficam nos roteiros dos lotes."""
from pathlib import Path
import copy
import hashlib
import html
import importlib.util
import json
import re
import subprocess
import sys

REV=Path(__file__).resolve().parent
WORK=REV.parent
BOOK=WORK.parent
ROOT=next(p for p in REV.parents if (p/"CATALOGO.md").is_file())
sys.path.insert(0,str(REV/"lote-I-II"))
from aplicar import simular
from verificar import Estudo,Fluido

def read(p):return json.loads(p.read_text(encoding="utf-8"))
def write(p,t):
    assert "\u2014" not in t,str(p)
    p.write_text(t,encoding="utf-8",newline="\n")
def dump(p,obj):write(p,json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
def append(p,t):
    old=p.read_text(encoding="utf-8")
    assert t.splitlines()[0] not in old,"Entrada já existente: "+t.splitlines()[0]
    assert "\u2014" not in t
    p.write_text(old.rstrip()+"\n\n"+t.rstrip()+"\n",encoding="utf-8",newline="\n")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

class Lote:
    def __init__(self,cols):
        self.cols=cols;self.nome="-".join(cols);self.h=REV/f"lote-{self.nome}";self.h.mkdir(exist_ok=True)
        self.data={c:read(WORK/f"1qapgen-coluna-{c}-dados.json") for c in cols};self.props=[]
        if not (self.h/"antes-dados.json").exists():
            dump(self.h/"antes-dados.json",self.data)
            dump(self.h/"antes-pendencias.json",{c:read(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json") for c in cols})
            dump(self.h/"base-historica.json",dict(commit=subprocess.run(["git","rev-parse","HEAD"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip(),hashes={p.name:sha(p) for p in WORK.glob("*-dados.json")}))
    def prop(self,c,n,campo,novo,motivo,evidencia,tipo="nota",frente="A",antigo=None,confianca="alta"):
        grupo,chave,attr=campo.split(".");r=next(x for x in self.data[c][grupo] if str(x["numero" if grupo=="linhas" else "id"])==chave)
        antigo=r[attr] if antigo is None else antigo
        assert r[attr].count(antigo)==1,(c,n,campo)
        self.props.append(dict(id=f"P{len(self.props)+1:03}",coluna=c,unidade=f"{c},{n}",campo=campo,antigo=antigo,novo=novo,motivo=motivo,evidencia=evidencia,tipo=tipo,frente=frente,confianca=confianca,estado="aguarda segunda conferência"))
    def guardar(self,config):
        dump(self.h/"propostas.json",self.props);dump(self.h/"config.json",config)
        print(self.nome,len(self.props),"propostas registradas; dados não alterados")
    def aplicar(self,razoes):
        props=read(self.h/"propostas.json");antes=read(self.h/"antes-dados.json")
        assert self.data==antes,"Dados mudaram desde o preparo"
        assert set(razoes)=={p["id"] for p in props},"Falta conferir alguma proposta"
        for p in props:
            estado,motivo=razoes[p["id"]]
            assert estado in ("aceita","recusada")
            assert not (p["confianca"]=="baixa" and estado=="aceita")
            p.update(estado=estado,motivo_conferencia=motivo,segunda_conferencia="09/12/2026: segunda passagem pela mesma sessão independente, depois do registro das propostas; sem outro agente.")
        aceitas=[p for p in props if p["estado"]=="aceita"]
        # A última troca inválida precisa impedir toda a operação, inclusive as anteriores.
        teste=copy.deepcopy(aceitas)
        if teste:
            teste[-1]["antigo"]="TRECHO_INEXISTENTE_TESTE_FINAL"
            try:simular(antes,teste)
            except AssertionError:pass
            else:raise AssertionError("O pré-exame aceitou uma troca inexistente")
        novos=simular(antes,props)
        conf=read(self.h/"config.json")
        for c,d in novos.items():
            changed_original=[r["numero"] for a,r in zip(antes[c]["linhas"],d["linhas"]) if a["original"]!=r["original"]]
            if changed_original:
                ret=conf.get("retificacoes",[])
                assert all(any(x["coluna"]==c and x["linha"]==n and len(x["passos_F37"])==4 for x in ret) for n in changed_original)
            d["revisao_2026_12_09"]={"lote":self.nome,"estado":"rascunho revisto; aprovação filológica pendente","relatorio":f"revisao/lote-{self.nome}/RELATORIO.md"}
        textos={c:json.dumps(d,ensure_ascii=False,indent=2)+"\n" for c,d in novos.items()}
        assert all("\u2014" not in t for t in textos.values())
        # Nenhum dado é gravado antes de todas as correspondências e retificações passarem.
        for c,t in textos.items():write(WORK/f"1qapgen-coluna-{c}-dados.json",t)
        dump(self.h/"aceitas.json",props);dump(self.h/"aplicadas.json",aceitas)
        self.data=novos
        print(self.nome,len(aceitas),"trocas aplicadas;",len(props)-len(aceitas),"recusadas")

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def sincronizar(lote):
    h=lote.h;cfg=read(h/"config.json");before=read(h/"antes-dados.json");olds=read(h/"antes-pendencias.json")
    closed=set(cfg.get("fechadas",[]));arch=[];audits=[];pend_all={};changes=read(h/"aplicadas.json")
    for c,d in lote.data.items():
        ns={n["id"]:n["texto"] for n in d["notas"]};pend=[]
        for row in d["linhas"]:
            n=row["numero"];prior=[x for x in olds[c] if x["linha"]==n]
            for p in prior:
                if p["id"] in closed:arch.append(dict(p,proposta_atual=row["portugues"],estado="dúvida fechada lexicalmente; passagem sem aprovação filológica",revisao="09/12/2026"))
            kept=[x for x in prior if x["id"] not in closed]
            ids=cfg.get("ordem_pendencias",{}).get(f"{c},{n}",[x["id"] for x in kept])
            count=row["portugues"].count("[?]")
            assert len(ids)==count,(c,n,ids,count)
            for pos,ident in enumerate(ids,1):
                old=next((x for x in kept if x["id"]==ident),None)
                note_ids=old["notas"] if old else cfg["novas_pendencias"][ident]
                item=dict(old or {},id=ident,material=d["material"],testemunho=d["testemunho"],coluna=c,linha=n,ocorrencia=pos,original=row["original"],proposta_portuguesa=row["portugues"],notas=note_ids,motivo="\n\n".join(ns[x] for x in note_ids),estado="revisão futura em outro projeto; não validado",revisao="09/12/2026")
                pend.append(item)
            es=len(re.findall(r"\be\b",row["portugues"],re.I));ws=cfg["waw"].get(c,{}).get(n,[])
            assert es==len(ws),(c,n,es,ws)
            audits.append(dict(unidade=f"{c},{n}",original=row["original"],portugues=row["portugues"],analise=row["analise"],conjuncoes_conferidas=ws,quantidade_e_portugues=es,evidencia=cfg["paginas_por_registro"][f"{c},{n}"]))
        pend_all[c]=pend;dump(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json",pend)
        md=BOOK/f"1qapgen-coluna-{c}.md";old=md.read_text(encoding="utf-8");head=old.split("## Texto",1)[0]
        head=re.sub(r"^- Estado:.*$",f"- Estado: rascunho revisto no lote {lote.nome}, 09/12/2026; dúvidas e aprovação filológica pendentes.",head,flags=re.M)
        write(md,head+"## Texto\n\n"+"\n\n".join(f"**{c},{r['numero']}**\n\n{r['original']}\n\n{r['portugues']}" for r in d["linhas"])+"\n\n## Notas da coluna\n\n"+"\n\n".join(f"### {n['id']}: {n.get('linhas','')}\n\n{n['texto']}" for n in d["notas"])+f"\n\n## Termos enviados ao glossário\n\nVer GLOSSARIO.md, revisão de 09/12/2026, lote {lote.nome}. [Relatório](_trabalho/revisao/lote-{lote.nome}/RELATORIO.md). Nomes continuam propostas.\n")
        marker=f"## Análise corrente: revisão de 09/12/2026, lote {lote.nome}"
        ap=WORK/f"1qapgen-coluna-{c}-analise.md";old=ap.read_text(encoding="utf-8").split("\n\n"+marker)[0]
        write(ap,old.rstrip()+"\n\n"+marker+"\n\nO registro inicial acima é histórico. Os dados correntes e a leitura abaixo incorporam as propostas conferidas.\n\n"+"\n\n".join(f"### {c},{r['numero']}\n\n{r['original']}\n\n{r['analise']}" for r in d["linhas"])+"\n")
        for ending,body in [("consultas.md",cfg["consultas"].get(c,"Sem nova consulta lexical nesta coluna; referências históricas distinguidas das atuais nas notas.")),("conferencia.md",f"Releitura integral, propostas e segunda conferência em [lote-{lote.nome}](revisao/lote-{lote.nome}/RELATORIO.md). As imagens e limites constam das notas. Não se alega colação com outro testemunho. {len(d['linhas'])} registros; {len(pend)} marcas abertas. "+cfg.get("conferencia_extra",{}).get(c,""))]:
            p=WORK/f"1qapgen-coluna-{c}-{ending}";marker=f"## Revisão de 09/12/2026, lote {lote.nome}";old=p.read_text(encoding="utf-8").split("\n\n"+marker)[0];write(p,old.rstrip()+"\n\n"+marker+"\n\n"+body+"\n")
        if any(p["coluna"]==c and p["campo"].endswith(".original") for p in changes):
            p=WORK/f"1qapgen-coluna-{c}-original.txt";old=p.read_text(encoding="utf-8")
            for a,r in zip(before[c]["linhas"],d["linhas"]):
                if a["original"]!=r["original"]:
                    assert old.count(a["original"])==1;old=old.replace(a["original"],r["original"],1)
            write(p,old)
    dump(h/"fechadas.json",arch);dump(h/"auditoria-linhas.json",audits)
    dump(h/"auditoria-duvidas.json",cfg["duvidas"])
    if cfg.get("retificacoes"):dump(h/"retificacoes.json",cfg["retificacoes"])
    data=[read(WORK/f"1qapgen-coluna-{c}-dados.json") for c in ("I","II","V","VI","VII","X","XI","XII","XIII","XIV","XV","XVI","XVII","XIX","XX","XXI","XXII")]
    revistas=[d["coluna"] for d in data if d.get("revisao_2026_12_09")]
    ger=ROOT/"ferramentas/gerar-html-1qapgen.py";text=ger.read_text(encoding="utf-8")
    status=f'<p class="status"><strong>Rascunho: revisão parcial.</strong> Colunas revistas em 09/12/2026: {", ".join(revistas)}. As demais colunas e o apêndice aguardam esta revisão. Aprovação filológica de Walber e dúvidas assinaladas pendentes.</p>'
    text=re.sub(r'<p class="status">.*?</p>',lambda m:status,text,count=1);write(ger,text)
    module(ger,"estudo_atual").generate()
    m=module(ROOT/"ferramentas/leitura-fluida/gerar.py","leitor_atual");fichas=read(ROOT/"ferramentas/leitura-fluida/livros.json")
    for f in fichas:
        if f["id"]=="1qapgen":m.gera_livro(f)
        else:f["_conta"]=f"{len(list((ROOT/f['pasta']).glob(f['dados'][0])))} {f['unidade_plural']}"
    m.gera_estante(fichas)
    dump(h/"nomes-conferidos.json",dict(arquivo="ferramentas/leitura-fluida/nomes/1qapgen.tsv",sha256=sha(ROOT/"ferramentas/leitura-fluida/nomes/1qapgen.tsv"),resultado="Nenhuma nova forma onomástica decidida; tabela conservada."))

def verificar(lote):
    h=lote.h;est=Estudo();est.feed((BOOK/"1qapgen-leitura.html").read_text(encoding="utf-8"));flu=Fluido();flu.feed((BOOK/"1qapgen-leitura-fluida.html").read_text(encoding="utf-8"))
    tot=nn=marks=rd=0
    for p in WORK.glob("*-dados.json"):
        d=read(p)
        if "unidades" in d:units=[(f"1Q20-{u['fragmento']}",u["linhas"]) for u in d["unidades"]];tag="1Q20";md=(BOOK/"1q20-fragmentos.md").read_text(encoding="utf-8")
        else:tag=d["coluna"];units=[(tag,d["linhas"])];md=(BOOK/f"1qapgen-coluna-{tag}.md").read_text(encoding="utf-8")
        assert "\u2014" not in md
        for col,rows in units:
            for r in rows:
                ident=f"linha-{col}-{r['numero']}";tot+=1;marks+=r["portugues"].count("[?]");rd+="[?]" in r["portugues"]
                assert est.valores[(ident,"original")]==r["original"] and est.valores[(ident,"translation")]==r["portugues"],ident
                assert r["portugues"] in md and r["original"] in md,ident
                assert f"v{col}-{r['numero']}" in flu.valores,ident
        for note in d["notas"]:
            nn+=1;assert est.valores[(f"nota-{tag}-{note['id']}","texto")]==note["texto"] and note["texto"] in md
    assert tot==350 and nn==207 and len(flu.valores)==tot and flu.duvidas==marks
    assert len(est.ids)==len(set(est.ids))
    before=read(h/"antes-dados.json");expected=simular(before,read(h/"aplicadas.json"))
    for c in lote.cols:
        now=read(WORK/f"1qapgen-coluna-{c}-dados.json");expected[c]["revisao_2026_12_09"]=now["revisao_2026_12_09"];assert now==expected[c]
        ps=read(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json")
        assert len({x["id"] for x in ps})==len(ps)
        for row in now["linhas"]:
            these=[x for x in ps if x["linha"]==row["numero"]];assert len(these)==row["portugues"].count("[?]")
            assert all(x["original"]==row["original"] and x["proposta_portuguesa"]==row["portugues"] for x in these)
    base=read(h/"base-historica.json")
    for name,hashed in base["hashes"].items():
        if name not in {f"1qapgen-coluna-{c}-dados.json" for c in lote.cols}:assert sha(WORK/name)==hashed,"Dados fora do lote alterados"
    v=dict(data="09/12/2026",lote=lote.nome,registros=tot,notas=nn,marcas=marks,registros_com_duvida=rd,trocas=len(read(h/"aplicadas.json")),falhas=0,limite="Correspondência de arquivos, não validação filológica; HTML sem inspeção visual nesta revisão.")
    dump(h/"verificacao.json",v);print(json.dumps(v,ensure_ascii=True));return v

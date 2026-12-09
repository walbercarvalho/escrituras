"""Sincroniza pendências e cópias de leitura do lote, preservando o histórico inicial."""
from pathlib import Path
import hashlib
import importlib.util
import json
import re

HERE=Path(__file__).resolve().parent
WORK=HERE.parents[1]
BOOK=WORK.parent
ROOT=next(p for p in HERE.parents if (p/"CATALOGO.md").is_file())
def grava(p,t): p.write_text(t,encoding="utf-8",newline="\n")
def js(p,d): grava(p,json.dumps(d,ensure_ascii=False,indent=2)+"\n")
def carrega(p): return json.loads(p.read_text(encoding="utf-8"))

WAW={"I":{"1":["ועם"],"3":["ורזא"],"25":["ולקלל"],"26":["ובמשלהן"],"27":["ולמחת"],"29":["ואף"]},
     "II":{"1":["ומן","ולנפיל[ין]"],"2":["ולבי"],"3":["ועלת","[ואמרת]"],"6":["ולא"],"7":["ולא"],"8":["וב…"],"9":["ואמרת","ויא"],"10":["ונשמתי","ואנה"],"12":["וכדי"],"13":["ועמי","ולי","ויא"],"15":["ומנך","ומנך"],"16":["ולא","ולא","ולא"],"17":["ושחת","ורוחך"],"19":["וכולא"],"20":["וכולא","ורעי","ועם"],"21":["ולה","וכדי"],"23":["ואזל","ותמן"],"24":["[ו]אמר","ויא"],"25":["ואמר"]}}

C={
 ("I","1"):(["II:927/PDF244"],"fechar", "Nome planta documentado; referente perdido conservado como lacuna."),
 ("I","10"):(["II:1409/PDF726"],"manter", "Fim e parte estão documentados; falta o complemento que decidiria o sentido."),
 ("I","26"):(["II:855-856/PDF172-173","II:1582-1583/PDF899-900"],"reformular", "Nem a análise integral de ובמשלהן nem a construção שלה הוא foi demonstrada; o futuro do suplemento é interpretativo."),
 ("I","27"):(["II:897/PDF214","II:760/PDF77"],"reformular", "Busca sem ל e mem infinitivo: נחת e מחא; não se fecha a formação e o contexto só pelo parentesco."),
 ("I","28"):(["II:1035/PDF352"],"manter", "O infinitivo de fazer é legível; a relação de humanos com à terra está perdida."),
 ("I","29"):(["II:1035/PDF352"],"reformular", "Perfeito e particípio Peal coincidem nas consoantes; há ainda homografia nominal."),
 ("II","1"):(["I:366-367/PDF382-383"],"manter", "Nomes de concepção/gravidez; o referente de pertencimento aos nefilin continua suprido."),
 ("II","4"):(["II:1048/PDF365"],"manter", "Busca de מועד por עוד: chamar por testemunha documentado em hebraico; a construção aramaica não fica provada."),
 ("II","8"):(["I:473/PDF489"],"reformular", "Busca de בחלץ por חלץ: lombos/retirar não demonstra ímpeto no contexto qumrânico."),
 ("II","10"):(["II:1067/PDF384","II:1097/PDF414","II:879/PDF196"],"reformular", "Verbete correto ענתא localizado; tempo e dever conjugal concorrem. Bainha é documentada, a metáfora continua aberta."),
 ("II","13"):(["I:86/PDF102","II:1458/PDF775"],"manter", "אנס documenta conter/forçar; רוח admite espírito, disposição e sopro, sem equivalência automática com raiva."),
 ("II","19"):(["II:1454/PDF771"],"manter", "Busca de רטת por רהט; a entrada não comprova diretamente a forma curta."),
 ("II","23"):(["II:1486/PDF803","I:121/PDF137","II:1221/PDF538"],"fechar parcialmente", "Fecha só vontade, רעותא com sufixo. ארכבתא tem consoantes diferentes de ארקבת; Parwayin permanece não identificado."),
 ("II","26"):(["I:292/PDF308","II:1083-1084/PDF400-401"],"reformular", "דחל confirma temor, mas a ligação com לעליך continua discutível; consultada também a família de entrar."),
}

def main():
    data={c:carrega(WORK/f"1qapgen-coluna-{c}-dados.json") for c in ("I","II")}
    antigas=carrega(HERE/"pendencias-antes.json") if (HERE/"pendencias-antes.json").exists() else {c:carrega(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json") for c in ("I","II")}
    js(HERE/"pendencias-antes.json",antigas)
    fechadas=[];auditoria=[];atuais={};duvidas=[]
    for c,d in data.items():
        notas={n["id"]:n["texto"] for n in d["notas"]}
        pend=[]
        for old in antigas[c]:
            r=next(r for r in d["linhas"] if r["numero"]==old["linha"])
            pags,decisao,motivo=C[(c,r["numero"])]
            fecha=old["id"] in ("1QAPGEN-I-1-1","1QAPGEN-II-23-1")
            duvidas.append(dict(id=old["id"],unidade=f"{c},{r['numero']}",original=r["original"],proposta_antes=old["proposta_portuguesa"],proposta_depois=r["portugues"],decisao="fechada lexicalmente" if fecha else decisao,paginas_abertas=pags,motivo=motivo))
            if fecha:
                fechado=dict(old);fechado.update(estado="dúvida lexical fechada na revisão de 09/12/2026; não equivale à aprovação da passagem",proposta_atual=r["portugues"],evidencia=pags,motivo_fechamento=motivo)
                fechadas.append(fechado);continue
            item=dict(old)
            if c=="II" and r["numero"]=="23":
                item["ocorrencia_anterior"]=old["ocorrencia"];item["ocorrencia"]=old["ocorrencia"]-1
            item.update(original=r["original"],proposta_portuguesa=r["portugues"],motivo="\n\n".join(notas[n] for n in item["notas"]),revisao="09/12/2026: dúvida mantida, com consulta e limites em auditoria-duvidas.json")
            pend.append(item)
        for n,note in (("20","N16"),("22","N17")) if c=="II" else ():
            r=next(r for r in d["linhas"] if r["numero"]==n)
            item=dict(id=f"1QAPGEN-II-{n}-1",material=d["material"],testemunho=d["testemunho"],coluna=c,linha=n,ocorrencia=1,original=r["original"],proposta_portuguesa=r["portugues"],notas=[note],motivo=notas[note],estado="revisão futura em outro projeto; não validado",revisao="09/12/2026: nova marca da revisão")
            pend.append(item)
            duvidas.append(dict(id=item["id"],unidade=f"II,{n}",original=r["original"],proposta_depois=r["portugues"],decisao="nova marca",paginas_abertas=["I:588-589/PDF604-605","II:1258/PDF575"] if n=="20" else ["II:1454/PDF771"],motivo=notas[note]))
        ordem={r["numero"]:i for i,r in enumerate(d["linhas"])}
        pend.sort(key=lambda r:(ordem[r["linha"]],r["ocorrencia"]))
        assert len(pend)==sum(r["portugues"].count("[?]") for r in d["linhas"])
        js(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json",pend);atuais[c]=pend

        for r in d["linhas"]:
            es=len(re.findall(r"\be\b",r["portugues"],re.I));ws=WAW[c].get(r["numero"],[])
            assert es==len(ws),(c,r["numero"],es,ws)
            auditoria.append(dict(unidade=f"{c},{r['numero']}",pagina_pdf=53 if c=="I" or int(r["numero"].split("-")[0])<=16 else 55,
                                  original=r["original"],portugues=r["portugues"],analise_corrente=r["analise"],conjuncoes_conferidas=ws,
                                  quantidade_e_portugues=es,resultado="Texto, análise, preposições, sufixos, formas verbais e limites relidos contra a imagem; ressalvas nas notas e na auditoria de dúvidas."))

        # Markdown: a parte editorial fixa permanece, o texto e as notas vêm dos dados.
        md=BOOK/f"1qapgen-coluna-{c}.md";anterior=md.read_text(encoding="utf-8")
        cab=anterior.split("## Texto",1)[0].replace("- Data: 06/12/2026.","- Data: 06/12/2026; revisão do lote I-II em 09/12/2026.")
        cab=cab.replace("- Estado: rascunho conferido; revisão futura e aprovação de Walber pendentes.","- Estado: rascunho revisto no lote I-II; dúvidas abertas e aprovação de Walber pendentes.")
        cab=cab.replace("- Estado: rascunho conferido e corrigido; revisão futura e aprovação de Walber pendentes.","- Estado: rascunho revisto no lote I-II; dúvidas abertas e aprovação de Walber pendentes.")
        texto=cab+"## Texto\n\n"+"\n\n".join(f"**{c},{r['numero']}**\n\n{r['original']}\n\n{r['portugues']}" for r in d["linhas"])
        texto+=f"\n\n## Notas da coluna\n\n"+"\n\n".join(f"### {n['id']}: {n['linhas']}\n\n{n['texto']}" for n in d["notas"])
        texto+="\n\n## Termos enviados ao glossário\n\nVer GLOSSARIO.md, seção 1QapGen: revisão de 09/12/2026. Formas dos nomes continuam propostas. [Relatório do lote](_trabalho/revisao/lote-I-II/RELATORIO.md).\n"
        grava(md,texto)
        ap=WORK/f"1qapgen-coluna-{c}-analise.md";hist=ap.read_text(encoding="utf-8").split("\n\n## Análise corrente: revisão de 09/12/2026")[0]
        corrente="\n\n## Análise corrente: revisão de 09/12/2026\n\nA análise de 06/12 acima é histórica, anterior às retificações. Para a revisão atual, valem os dados e os registros abaixo. Não houve nova alteração da transcrição.\n\n"
        corrente+="\n\n".join(f"### {c},{r['numero']}\n\n{r['original']}\n\n{r['analise']}" for r in d["linhas"])
        grava(ap,hist.rstrip()+corrente+"\n")
        cp=WORK/f"1qapgen-coluna-{c}-consultas.md";hist=cp.read_text(encoding="utf-8").split("\n\n## Revisão de 09/12/2026: consultas efetivamente reabertas")[0]
        corpo="\n\n## Revisão de 09/12/2026: consultas efetivamente reabertas\n\n"
        for (col,n),(pags,decisao,motivo) in C.items():
            if col==c:corpo+=f"### {c},{n}\n\n{'; '.join(pags)}. {motivo} Decisão: {decisao}.\n\n"
        if c=="II":corpo+="Novas dúvidas: II,20, Jastrow I p.588-589/PDF604-605 e II p.1258/PDF575; II,22, II p.1454/PDF771. Coerência de alterar: II p.1606/PDF923. Todas essas páginas foram abertas em imagem nesta tarefa. As referências onomásticas e as demais consultas antigas não listadas aqui são históricas e não foram repetidas.\n"
        grava(cp,hist.rstrip()+corpo)
        fp=WORK/f"1qapgen-coluna-{c}-conferencia.md";hist=fp.read_text(encoding="utf-8").split("\n\n## Revisão de 09/12/2026")[0]
        grava(fp,hist.rstrip()+f"\n\n## Revisão de 09/12/2026\n\n{len(d['linhas'])} registros relidos em duas passagens contra as imagens; original aramaico preservado. Auditoria por registro, propostas e segunda conferência em [revisao/lote-I-II](revisao/lote-I-II/RELATORIO.md). As análises antigas foram sincronizadas, inclusive a atribuição de רטת a II,19, já corrigida na transcrição antes desta revisão. Não houve nova retificação pela F37. Depois das propostas, o inglês foi lido somente nos segmentos I-II de PDF54 e PDF56 para conferir omissões; não gerou importação de leitura para o corpo. {sum(r['portugues'].count('[?]') for r in d['linhas'])} marcas abertas em {sum('[?]' in r['portugues'] for r in d['linhas'])} registros. Aprovação de Walber pendente.\n")

    js(HERE/"fechadas.json",fechadas);js(HERE/"auditoria-duvidas.json",duvidas);js(HERE/"auditoria-linhas.json",auditoria)
    tabela="# Conferência por registro, lote I-II\n\nAs listas de ו foram identificadas nas imagens; a contagem só verifica a correspondência com e. Não é análise morfológica automática.\n\n| Registro | PDF | ו | e no português | Resultado |\n|---|---:|---:|---:|---|\n"
    tabela+="\n".join(f"| {a['unidade']} | {a['pagina_pdf']} | {len(a['conjuncoes_conferidas'])} | {a['quantidade_e_portugues']} | relido; análise e ressalvas no JSON |" for a in auditoria)+"\n"
    grava(HERE/"auditoria-linhas.md",tabela)
    js(HERE/"depois.json",{c:dict(registros=len(d["linhas"]),notas=len(d["notas"]),marcas=sum(r["portugues"].count("[?]") for r in d["linhas"]),registros_com_duvida=sum("[?]" in r["portugues"] for r in d["linhas"])) for c,d in data.items()})

    spec=importlib.util.spec_from_file_location("estudo",ROOT/"ferramentas/gerar-html-1qapgen.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.generate()
    spec=importlib.util.spec_from_file_location("fluido",ROOT/"ferramentas/leitura-fluida/gerar.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    fichas=carrega(ROOT/"ferramentas/leitura-fluida/livros.json")
    for ficha in fichas:
        if ficha["id"]=="1qapgen":m.gera_livro(ficha)
        else:
            ficha["_conta"]=f"{len(list((ROOT/ficha['pasta']).glob(ficha['dados'][0])))} {ficha['unidade_plural']}"
    m.gera_estante(fichas)
    nomes=ROOT/"ferramentas/leitura-fluida/nomes/1qapgen.tsv"
    nomes.read_text(encoding="utf-8")
    js(HERE/"nomes-conferidos.json",dict(arquivo=str(nomes.relative_to(ROOT)),sha256=hashlib.sha256(nomes.read_bytes()).hexdigest(),resultado="Tabela conferida; nenhuma forma nova ou decisão onomástica neste lote. Conservada sem troca artificial."))
    integ=carrega(WORK/"1qapgen-integridade-final.json")
    for item in integ["arquivos"]:
        item["atual"]=hashlib.sha256((ROOT/item["arquivo"]).read_bytes()).hexdigest();item["igual"]=item["atual"]==item["esperado"];assert item["igual"]
    integ["data"]="09/12/2026";js(HERE/"integridade-fontes.json",integ)
    print(f"Entregas geradas; {len(auditoria)} registros auditados; {sum(len(a['conjuncoes_conferidas']) for a in auditoria)} conjunções conferidas; {len(fechadas)} dúvidas lexicais fechadas")

if __name__=="__main__":main()

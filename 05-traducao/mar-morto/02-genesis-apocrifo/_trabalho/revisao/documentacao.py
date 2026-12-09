"""Registros editoriais por lote; só recebe resultados já conferidos."""
from pathlib import Path
import collections
import json
import re
from rotina import ROOT,WORK,BOOK,REV,read,write,dump,append

def documentar(lote,resumo,glossario,coerencia,licao="",proximo=""):
    h=lote.h;v=read(h/"verificacao.json");assert v["falhas"]==0
    cfg=read(h/"config.json");antes=read(h/"antes-dados.json");props=read(h/"aceitas.json");aps=read(h/"aplicadas.json")
    pares={c:read(WORK/f"1qapgen-coluna-{c}-dados.json") for c in lote.cols}
    pend={c:read(WORK/f"1qapgen-coluna-{c}-revisao-pendente.json") for c in lote.cols}
    nrows=sum(len(d["linhas"]) for d in pares.values());nn=sum(len(d["notas"]) for d in pares.values())
    bmarks=sum(r["portugues"].count("[?]") for d in antes.values() for r in d["linhas"]);amarks=sum(len(p) for p in pend.values())
    bu=sum("[?]" in r["portugues"] for d in antes.values() for r in d["linhas"]);au=sum("[?]" in r["portugues"] for d in pares.values() for r in d["linhas"])
    palavra=sum(bool(re.search("[\u05d0-\u05ea]",r["original"])) for d in pares.values() for r in d["linhas"])
    cfields=collections.Counter(p["campo"].split(".")[-1] for p in aps);tipos=collections.Counter(p["tipo"] for p in aps)
    wav=sum(len(a["conjuncoes_conferidas"]) for a in read(h/"auditoria-linhas.json"));ref=h.relative_to(ROOT).as_posix()+"/RELATORIO.md"
    write(h/"coerencia.md",f"# Coerência, lote {lote.nome}\n\n09/12/2026.\n\n"+coerencia+"\n")
    # As seções anteriores de outros lotes permanecem, inclusive suas contagens históricas.
    pending=ROOT/"REVISAO-PENDENTE.md";t=pending.read_text(encoding="utf-8")
    candidates=[m for m in re.finditer(r"^## .*1QapGen.*$",t,re.M) if ("V-VII" in m.group() and lote.cols==["V","VI","VII"]) or ("X-XIV" in m.group() and lote.cols==["X","XI","XII","XIII","XIV"]) or ("XV-XVII" in m.group() and lote.cols==["XV","XVI","XVII"]) or ("XIX-XX," in m.group() and lote.cols==["XIX","XX"]) or ("XXI-XXII," in m.group() and lote.cols==["XXI","XXII"])]
    assert len(candidates)==1,[m.group() for m in candidates]
    start=candidates[0].start();end=t.find("\n## ",candidates[0].end());end=len(t) if end<0 else end
    # Preserva os quadros onomásticos, que não são decididos pela revisão.
    sec=t[start:end];onom=""
    markers=[sec.find(x) for x in ("### Propostas onomásticas","Propostas onomásticas adicionais","Propostas onomásticas deste lote.") if sec.find(x)>=0]
    if markers:onom="\n"+sec[min(markers):]
    table=f"## 1QapGen {lote.nome}: revisão de 09/12/2026\n\nEstado atual: {amarks} marcas em {au} registros; antes {bmarks} em {bu}. {len(cfg.get('fechadas',[]))} marcas fechadas; {len(cfg.get('novas_pendencias',{}))} novas. Original, proposta e motivos nas pendências de cada coluna. [Relatório]({ref}). Nenhuma aprovação filológica ou onomástica foi declarada. Identificadores históricos preservados; ocorrência indica a posição atual.\n\n| ID | Passagem | Notas | Entrega |\n|---|---|---|---|\n"
    for c,ps in pend.items():
        for p in ps:table+=f"| {p['id']} | {c},{p['linha']}, marcador {p['ocorrencia']} | {', '.join(p['notas'])} | [texto](05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-coluna-{c}.md) |\n"
    pending.write_text(t[:start]+table+onom+"\n"+t[end:],encoding="utf-8",newline="\n")
    append(ROOT/"GLOSSARIO.md",f"## 1QapGen: revisão de 09/12/2026, lote {lote.nome}\n\n"+glossario+f"\n\n[Relatório]({ref}). Nomes e títulos continuam com as propostas anteriores, sem decisão nova de Walber.")
    append(ROOT/"PROGRESSO.md",f"## Gênesis Apócrifo: revisão de {lote.nome}, 09/12/2026\n\n{nrows} registros relidos, {palavra} com palavras, {nn} notas. {len(props)} propostas: {len(aps)} aplicadas e {len(props)-len(aps)} recusadas; {cfields['portugues']} trocas no português, {cfields['texto']} nas notas, {cfields['analise']} nas análises e {cfields['original']} na transcrição. Marcas do lote: {bmarks} em {bu} registros para {amarks} em {au}. Livro: {v['marcas']} marcas em {v['registros_com_duvida']} registros. Entregas geradas novamente; 350 registros e 207 notas conferidos, zero falhas estruturais. [Relatório]({ref}). Continuidade autorizada na F54; próximo: {proximo}. Aprovação filológica e nomes pendentes.")
    lesson_id=""
    if licao:
        path=ROOT/"LICOES.md";old=path.read_text(encoding="utf-8");number=max(map(int,re.findall(r"^#{1,4} L(\d+)",old,re.M)))+1;lesson_id=f"L{number:03}"
        title,body=licao.split("\n",1);append(path,f"### {lesson_id}: {title}\n\nData: 09/12/2026. {body.strip()} Evidência: [relatório]({ref}). Revisão integral ainda em andamento.")
    append(ROOT/"DIARIO.md",f"## 09/12/2026: revisão de 1QapGen, lote {lote.nome}\n\n- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.\n- Releitura integral de {nrows} registros, {nn} notas e {wav} conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.\n- {len(props)} propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas {len(aps)}, recusadas {len(props)-len(aps)}. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.\n- {resumo.replace(chr(10),chr(10)+'  ')}\n- Marcas: {bmarks} em {bu} registros para {amarks} em {au}. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.\n- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.\n- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, {v['marcas']} marcadores em {v['registros_com_duvida']} registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.\n- Documentação atualizada; {lesson_id or 'sem nova lição geral neste lote'}. [Relatório]({ref}). Próximo: {proximo}, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.")
    tipo_table="\n".join(f"| {k} | {n} |" for k,n in tipos.items())
    refused="\n".join(f"- {p['unidade']}: {p['motivo_conferencia']}" for p in props if p["estado"]=="recusada")
    pages="; ".join(sorted({f"p.{p-25}/PDF{p}" for d in pares.values() for p in d["paginas_pdf"]}))
    report=f"""# Revisão do Gênesis Apócrifo, lote {lote.nome}

09/12/2026. Rascunho revisto, com dúvidas e aprovação filológica pendentes. Continuidade autorizada na F54, sem nova parada de avanço.

## Como foi feito

Leitura independente de cada registro contra a transcrição aramaica em imagem, {pages}, com a lista F52: cada ו, preposições e suas repetições, pronomes/sufixos, formas verbais, relação da análise com o português e colchetes. [Auditoria por linha](auditoria-linhas.json). As marcas foram reabertas no original e no Jastrow, com busca das formas e das raízes; [auditoria das dúvidas](auditoria-duvidas.json) e arquivos de consultas distinguem consulta atual de referência histórica.

[Propostas](propostas.json) salvas antes da segunda passagem pela imagem. A mesma sessão fez a reconferência, como no lote inicial; não se alega outro agente. [Decisões](aceitas.json), com motivo individual, e [trocas aplicadas](aplicadas.json). Hipóteses de baixa confiança não entraram. O script conferiu em memória todas as correspondências únicas antes de gravar; a última troca inexistente foi recusada no ensaio de falha. A aplicação foi reconstituída por script contra os dados anteriores.

O apoio inglês foi lido depois do aramaico, apenas nos segmentos do lote. Não se misturaram testemunhos nem se completaram lacunas por Gênesis. Os arquivos recebidos de fontes e dicionários continuam somente leitura. [Coerência por raiz](coerencia.md); nomes pendentes não decididos.

## Números

| Medida | Resultado |
|---|---:|
| Registros / com palavras | {nrows} / {palavra} |
| Notas / conjunções conferidas | {nn} / {wav} |
| Propostas / aplicadas / recusadas | {len(props)} / {len(aps)} / {len(props)-len(aps)} |
| Trocas no português / notas / análise / original | {cfields['portugues']} / {cfields['texto']} / {cfields['analise']} / {cfields['original']} |
| Marcas antes / depois | {bmarks} / {amarks} |
| Registros com marcas antes / depois | {bu} / {au} |
| Marcas fechadas / novas | {len(cfg.get('fechadas',[]))} / {len(cfg.get('novas_pendencias',{}))} |

Tipos contam campos alterados, não problemas independentes:

| Tipo | Trocas |
|---|---:|
{tipo_table}

## Correções, consultas e limites de sentido

{resumo}

## Recusadas

{refused or 'Nenhuma proposta recusada neste lote.'}

## Conferência das entregas

Markdown, estudo e leitor gerados novamente; estante regenerada. Tabela de nomes conferida e conservada, sem nova forma aprovada. [Verificação](verificacao.json): 350 registros, 207 notas, {v['marcas']} marcas em {v['registros_com_duvida']} registros, zero falhas. Cada original, português e nota correspondem aos dados; pendências correspondem aos marcadores; dados das demais colunas preservados. Não é validação filológica. Não houve inspeção visual do HTML nem teste de celular nesta revisão.

As referências históricas sem relação com os achados e marcadores não foram todas reabertas, sobretudo as onomásticas; as notas dizem quais foram repetidas. As páginas apresentadas como consulta nova foram abertas em imagem. A Study Edition não oferece aqui aparato por palavra para resolver cada forma rara; não se inventou um aparato nem se alegou leitura direta da bibliografia que ela cita.

## Pontos para Walber e continuidade

{coerencia}

Formas e identificações onomásticas continuam propostas, sem aprovação coletiva. Próximo: {proximo}, pela F54. {lesson_id+' registrada.' if lesson_id else 'Sem nova regra geral criada neste lote.'} O balanço final só será encerrado depois de todos os lotes.

[Leitor em português](../../../1qapgen-leitura-fluida.html) · [Estudo com aramaico](../../../1qapgen-leitura.html).
"""
    write(h/"RELATORIO.md",report)
    bal=BOOK/"balanco.md";old=bal.read_text(encoding="utf-8");cols=[]
    for p in WORK.glob("1qapgen-coluna-*-dados.json"):
        d=read(p)
        if d.get("revisao_2026_12_09"):cols.append(d["coluna"])
    order=["I","II","V","VI","VII","X","XI","XII","XIII","XIV","XV","XVI","XVII","XIX","XX","XXI","XXII"];cols.sort(key=order.index)
    aviso=f"**Atualização de 09/12/2026:** colunas revistas: {', '.join(cols)}. As demais colunas e o apêndice aguardam esta revisão. Há {v['marcas']} marcas em {v['registros_com_duvida']} registros no conjunto; 350 registros e 207 notas. Os números abaixo descrevem o encerramento do rascunho em 07/12. [Último relatório parcial](_trabalho/revisao/lote-{lote.nome}/RELATORIO.md). Aprovação filológica e onomástica pendentes."
    new=re.sub(r"\*\*Atualização de 09/12/2026:\*\*[^\n]*",lambda m:aviso,old,count=1);assert new!=old
    bal.write_text(new,encoding="utf-8",newline="\n")
    dump(h/"resumo.json",dict(lote=lote.nome,registros=nrows,notas=nn,conjuncoes=wav,propostas=len(props),aplicadas=len(aps),recusadas=len(props)-len(aps),antes_marcas=bmarks,depois_marcas=amarks,antes_registros_com_duvida=bu,depois_registros_com_duvida=au,licao=lesson_id,proximo=proximo))
    print(lote.nome,"documentado;",len(aps),"trocas;",amarks,"marcas abertas")

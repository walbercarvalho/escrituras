"""Fecha a documentação da revisão, sem resolver as dúvidas filológicas restantes."""
from pathlib import Path
import collections,json,re
from rotina import ROOT,BOOK,WORK,REV,read,write,dump,module,sha

cols=['I','II','V','VI','VII','X','XI','XII','XIII','XIV','XV','XVI','XVII','XIX','XX','XXI','XXII']
parts=[('I-II',cols[:2]),('V-VI-VII',cols[2:5]),('X-XI-XII-XIII-XIV',cols[5:10]),('XV-XVI-XVII',cols[10:13]),('XIX-XX',cols[13:15]),('XXI-XXII',cols[15:])]
ds={c:read(WORK/f'1qapgen-coluna-{c}-dados.json') for c in cols};ap=read(WORK/'1q20-fragmentos-dados.json')
rows=[(c,r) for c,d in ds.items() for r in d['linhas']]+[(f"1Q20-{u['fragmento']}",r) for u in ap['unidades'] for r in u['linhas']]
marks=sum(r['portugues'].count('[?]') for c,r in rows);rd=sum('[?]' in r['portugues'] for c,r in rows)
assert len(rows)==350 and marks==120 and rd==95
stats=[];closed=[];field=collections.Counter();types=collections.Counter()
for label,cs in parts+[('apendice-1Q20',[]),('X',['X'])]:
 h=REV/f'lote-{label}';ps=read(h/'aceitas.json');aa=[p for p in ps if p['estado']=='aceita'];closed+=read(h/'fechadas.json')
 nr=sum(len(ds[c]['linhas']) for c in cs) if cs else 23
 if label=='X':nr=1
 stats.append(dict(lote=label,registros=nr,propostas=len(ps),aplicadas=len(aa),recusadas=len(ps)-len(aa)))
 field.update(p['campo'].split('.')[-1] for p in aa);types.update(p['tipo'] for p in aa)
assert sum(s['propostas'] for s in stats)==348 and sum(s['aplicadas'] for s in stats)==333
assert len(closed)==17 and len({p['id'] for p in closed})==17
pending=[p for c in cols for p in read(WORK/f'1qapgen-coluna-{c}-revisao-pendente.json')]+read(WORK/'1q20-fragmentos-revisao-pendente.json')
assert len(pending)==120
closedids={p['id'] for p in closed};currentids={p['id'] for p in pending};assert not closedids&currentids
base=read(REV/'lote-I-II/base-historica.json')['commit']
tables='\n'.join(f"| {s['lote']} | {s['registros']} | {s['propostas']} | {s['aplicadas']} | {s['recusadas']} | [relatório](lote-{s['lote']}/RELATORIO.md) |" for s in stats)
per=[]
for c in cols:
 d=ds[c];rr=d['linhas'];per.append((c,len(rr),sum(bool(re.search('[\u05d0-\u05ea]',r['original'])) for r in rr),len(d['notas']),sum(r['portugues'].count('[?]') for r in rr),sum('[?]' in r['portugues'] for r in rr)))
ar=[r for u in ap['unidades'] for r in u['linhas']];per.append(('Apêndice 1Q20',23,sum(bool(re.search('[\u05d0-\u05ea]',r['original'])) for r in ar),9,9,7))
counttable='\n'.join('| '+' | '.join(map(str,row))+' |' for row in per)
assert sum(r[2] for r in per)==307 and sum(r[3] for r in per)==207
out={}
def add(p,s):
 p=Path(p);old=p.read_text(encoding='utf-8');assert s.splitlines()[0] not in old;out[p]=old.rstrip()+'\n\n'+s.rstrip()+'\n'
rootref='05-traducao/mar-morto/02-genesis-apocrifo/'
reportref=rootref+'_trabalho/revisao/RELATORIO-FINAL.md'

out[REV/'lote-apendice-1Q20/RELATORIO.md']='''# Revisão do apêndice 1Q20

Releitura em 09/12/2026; documentação encerrada em 10/12/2026. Rascunho revisto, sem aprovação filológica e sem encaixe demonstrado nas colunas principais.

23 registros, 14 com palavras, nove notas e sete conjunções. Dezesseis propostas salvas antes da segunda passagem pelo original: quinze aplicadas, uma recusada. Uma troca no português, seis nas análises e oito nas notas. Marcas: oito em seis registros antes, nove em sete depois; nenhuma fechada, uma nova em 1ii,7, para de/que após ato.

Fonte: Study Edition p.26/PDF51, entrada 1Q20. Cada registro foi relido com a lista de conjunções, preposições, sufixos, formas verbais, estado nominal, restaurações e relação entre análise e português. [Auditoria por linha](auditoria-linhas.json). As consultas em imagem do Jastrow, buscas de formas e bases e referências anteriores estão nas notas. O apoio p.27/PDF52 foi lido depois do aramaico, sem completar o texto pelo inglês. Não houve alteração de transcrição.

As oito marcas anteriores permanecem: תתסך, pessoa/sujeito de ותתקיים, כביא, דאלין, אניתי, מתמחין, מת.תנין e contexto de עלמא. A identificação de uma família não resolveu as formas ou os nexos. A análise antiga pois estes não foi mantida como se fosse a análise corrente de despojados [?]. Pobres, a partir de דל, foi proposta recusada: a entrada não comprova sozinha דאלין com aleph. [Propostas](propostas.json), [segunda conferência](aceitas.json), [aplicadas](aplicadas.json), [dúvidas](auditoria-duvidas.json).

A mesma sessão independente reconferiu as propostas depois de gravá-las, sem outro agente. A aplicação exigiu correspondência única em todos os campos; uma troca inexistente no fim foi recusada no ensaio antes da escrita. Originais, análises históricas, arquivos recebidos e nomes foram preservados. Markdown, notas, análises, consultas e pendências foram sincronizados. A verificação global inclui este apêndice: [resultado](../verificacao-final.json).

Nenhum nome novo decidido. O vocabulário de ato, mundo/eternidade e título divino conserva a comparação com o livro, sem misturar os fragmentos às colunas. O fechamento do livro está no [relatório final](../RELATORIO-FINAL.md). Os marcadores não validam filologia; não houve inspeção visual do HTML ou teste de celular nesta revisão.
'''
out[REV/'lote-X/RELATORIO.md']='''# Complemento da revisão: X,16

Releitura e aplicação em 09/12/2026; documentação encerrada em 10/12/2026. Este complemento revê uma passagem já incluída no lote X-XIV; não acrescenta registros ao livro nem substitui aquela conferência integral.

Três propostas, todas aceitas: uma no português, uma na análise, uma na nota. Em X,16, פילא במשח passa de misturada [?] com óleo para embebida em óleo. Jastrow II p.1163/PDF480, פיל III/פילא II, foi aberto em imagem e documenta permeado/embebido. As páginas 1182 e 1184 da busca anterior não eram a entrada correta. A Study Edition p.32/PDF57 e o verbete foram reabertos depois de salvar as propostas. Nenhuma letra foi alterada.

Fecha-se 1QAPGEN-X-16-2. נשיפא permanece pura [?], sem forma exata comprovada nas famílias consultadas; II p.939-942/PDF256-259. A passagem passa de duas marcas para uma; a coluna, de sete para seis. Os outros registros conservam a revisão do lote X-XIV. [Propostas](propostas.json), [decisões](aceitas.json), [aplicadas](aplicadas.json), [fechada](fechadas.json), [verificação](verificacao.json).

A aplicação exigiu correspondência única e ensaio de falha antes da escrita. Dados, Markdown, análise corrente, nota, pendências e leitores foram sincronizados. O inglês já fora confrontado no lote X-XIV; não se alega nova consulta de todas as palavras ou nova revisão integral da coluna. A mesma sessão fez a segunda conferência, sem outro agente. Nomes e aprovação filológica continuam pendentes.
'''

# Lista de nomes para decisão posterior, sem mudar as propostas recebidas.
names=read(WORK/'1qapgen-XXI-XXII-propostas-onomasticas.json')
nametable='\n'.join('| '+' | '.join(str(n[k]).replace('|','/') for k in ['original','forma','primeira_ocorrencia','sentido_limite','consulta_limite'])+' |' for n in names)
out[REV/'NOMES-PARA-WALBER.md']='''# Nomes para Walber

10/12/2026. Nenhuma proposta onomástica foi decidida por esta revisão. O arquivo de cinquenta entradas de XXI-XXII e a tabela do leitor foram conservados. Os demais nomes continuam nas seções anteriores do [glossário](../../../../../GLOSSARIO.md) e de [revisão pendente](../../../../../REVISAO-PENDENTE.md).

Pontos encontrados: vogais convencionais sem confirmação própria; nome ou substantivo em Tura; leitura e categoria de Arqabat/Parwayin; identificação de Kaftukh e Chelbon; formas registradas como Arnam, Shamiavd e Darmesheq; grafias variantes de Gomer, Meshukh, Gichon, Sodom, Omeram e Tsevoyin. Não se normalizaram essas formas pela Bíblia conhecida nem se inventaram etimologias. As referências da tabela abaixo são as propostas históricas do arquivo recebido, não alegação de nova abertura de todas essas páginas.

| Original | Proposta no texto | Primeira ocorrência | Sentido e limite propostos | Consulta histórica e limite |
|---|---|---|---|---|
'''+nametable+'\n'

out[REV/'COERENCIA-FINAL.md']='''# Coerência por raiz

10/12/2026. A concordância inicial por raiz foi confrontada com os lotes e o glossário. Não se tratou coincidência de letras como identidade de palavra.

| Família | Tratamento e limite |
|---|---|
| רז | Mistério; não contar ארז, cedro, ou פרזלא, ferro, como ocorrências do lema. ב de ברזא em V,21 foi reposto. |
| רעות | Vontade em II,23; nossos pastores [?] em XXI,5 exige distinguir formação, flexão e contexto. Não aplicar a tradução de um homógrafo ao outro por busca de letras. |
| קושט | Verdade; em verdade onde há ב. VI,2 marca [na] porque a preposição não está escrita nessa forma. |
| רוח | Espírito, vento ou lado/direção conforme a construção. A diferença está documentada, sem converter todos os usos em título. |
| נצב | Planta para o nome em I,1, II,15 e XIV,13; plantar/fui plantado nas formas verbais. Não confundir classe de palavra com inconsistência lexical. |
| חסד | Não introduzido para substituir טבתא e outras palavras de bondade; sem ocorrência lexical nova que exija uniformização artificial. |
| חוי | Revelar em comunicação de mistério; mostrar na interpretação; informar em relato de fato. As diferenças de regência/contexto constam das notas e do glossário. חזה, ver, é outra família. |
| עין | Olho e fonte/nascente dependem do contexto; não resolver toda homografia com uma única palavra portuguesa. |

Também foram confrontados נחת, descer, e שגי, crescer/multiplicar por forma e tempo. נגד de viagem não foi confundido com substantivos de açoite. As recusas e os pontos ainda abertos ficam nos relatórios de cada lote. Nenhuma escolha lexical decidiu nomes pendentes.
'''

# Atualiza somente as seções deste livro na lista global de dúvidas.
rp=ROOT/'REVISAO-PENDENTE.md';t=rp.read_text(encoding='utf-8')
def replace_section(t,heading,new):
 start=t.index(heading);end=t.find('\n## ',start+len(heading));end=len(t) if end<0 else end
 return t[:start]+new.rstrip()+'\n'+t[end:]
assert t.count('| 1QAPGEN-X-16-2 |')==1
t='\n'.join(l for l in t.splitlines() if not l.startswith('| 1QAPGEN-X-16-2 |'))+'\n'
start=t.index('## 1QapGen X-XI-XII-XIII-XIV:');end=t.find('\n## ',start+3);section=t[start:end]
xms=sum(ds[c]['linhas'][i]['portugues'].count('[?]') for c in cols[5:10] for i in range(len(ds[c]['linhas'])))
xrd=sum('[?]' in r['portugues'] for c in cols[5:10] for r in ds[c]['linhas'])
section=re.sub(r'Estado atual:.*?(?=\n\n\| ID)',f'Estado atual após complemento de X,16: {xms} marcas em {xrd} registros; eram 30 marcas antes da revisão X-XIV. Três marcas fechadas e três novas no conjunto dessas cinco colunas. Original e proposta nas pendências por coluna. [Lote X-XIV]({rootref}_trabalho/revisao/lote-X-XI-XII-XIII-XIV/RELATORIO.md); [complemento]({rootref}_trabalho/revisao/lote-X/RELATORIO.md). Aprovação filológica e nomes pendentes.',section,flags=re.S)
t=t[:start]+section+t[end:]
appending=read(WORK/'1q20-fragmentos-revisao-pendente.json')
tab='\n'.join(f"| {p['id']} | {p['fragmento']},{p['linha']}, marcador {p['ocorrencia']} | {', '.join(p['notas'])} | [texto]({rootref}1q20-fragmentos.md) |" for p in appending)
t=replace_section(t,'## Apêndice 1Q20, 07/12/2026',f'''## Apêndice 1Q20: revisão de 09/12, encerramento em 10/12/2026

Nove marcas em sete registros; antes oito em seis. Nenhuma fechada; uma nova em 1ii,7. Original, proposta, motivos e notas nos arquivos da unidade. [Relatório]({rootref}_trabalho/revisao/lote-apendice-1Q20/RELATORIO.md). Encaixe e aprovação filológica pendentes.

| ID | Fragmento e linha | Nota | Entrega |
|---|---|---|---|
{tab}
''')
t=replace_section(t,'## 1QapGen: resumo da revisão parcial de 09/12/2026',f'''## 1QapGen: revisão encerrada em 10/12/2026

As 17 colunas e o apêndice foram revistos. Estado atual: 120 marcas em 95 registros, antes 128 em 102. Dezessete marcas fechadas e nove novas; as ocorrências conservam original, proposta e motivos, sem validação automática. A aprovação de continuidade da F54 não é aprovação filológica ou onomástica. Os números das entradas anteriores são históricos. [Relatório final]({reportref}); [pontos onomásticos]({rootref}_trabalho/revisao/NOMES-PARA-WALBER.md).
''')
out[rp]=t

add(ROOT/'GLOSSARIO.md',f'''## 1QapGen: fechamento da revisão em 10/12/2026

- X,16, פילא במשח: embebida em óleo, Jastrow II p.1163/PDF480, imagem aberta na revisão de 09/12. Fecha a segunda marca; נשיפא continua pura [?], sem identificação exata demonstrada nas famílias vistas.
- Apêndice 1ii,7: ato de [?], com que como alternativa de די, I p.293/PDF309. A relação da frase interrompida não foi resolvida.
- As análises e consultas do apêndice foram sincronizadas. Despojados [?], golpeados [?] e dados [?] continuam hipóteses; pobres para דאלין foi proposta recusada, sem forma exata confirmada.

[Coerência por raiz]({rootref}_trabalho/revisao/COERENCIA-FINAL.md). Os nomes e suas tabelas foram conservados; [pontos para Walber]({rootref}_trabalho/revisao/NOMES-PARA-WALBER.md). Nenhuma forma onomástica foi aprovada pelo agente.''')
lesson=ROOT/'LICOES.md';lt=lesson.read_text(encoding='utf-8');lid='L'+str(max(map(int,re.findall(r'^#{1,4} L(\d+)',lt,re.M)))+1).zfill(3)
add(lesson,f'''### {lid}: Confira a segmentação antes de afirmar que uma palavra não está no original

Data: 10/12/2026. Em XX,7 de 1QapGen, a nota antiga dizia que mãos não estava escrito. ודלידיהא admite ו + ד + ל + ידיהא: e o que [é] de suas mãos. A revisão retirou tudo, que não corresponde a כול nessa expressão, e não acrescentou fazem. Evidência: Study Edition p.40/PDF65; Jastrow I p.563-564/PDF579-580, imagens abertas; [balanço]({rootref}balanco.md), [lote XIX-XX]({rootref}_trabalho/revisao/lote-XIX-XX/RELATORIO.md).

Uso: em formas com prefixos e sufixos, confrontar a palavra recebida inteira com segmentações gramaticalmente possíveis antes de declarar um conteúdo ausente ou não encontrar sua entrada. Limite: segmentar não autoriza mudar letras, resolver toda flexão rara ou escolher uma variante sem os quatro passos da F37. A revisão deste rascunho está concluída; dúvidas e aprovação de Walber continuam pendentes.''')

out[REV/'RELATORIO-FINAL.md']=f'''# Revisão completa do rascunho do Gênesis Apócrifo

Encerramento: 10/12/2026. Releitura dos lotes em 09/12/2026, pelo escopo F53 e continuidade F54. As 17 colunas e o apêndice 1Q20 foram revistos. Estado: rascunho revisto, com dúvidas e aprovação filológica e onomástica pendentes.

## Alcance e método

350 registros editoriais distintos, 307 com palavras e 43 intervalos/espaços/vestígios sem palavra traduzível; 207 notas. Os intervalos não são versos completos recuperados. Texto-base: Study Edition, p.28-48/PDF53-73 ímpares; apêndice p.26/PDF51. Jastrow I-II consultado em imagem nas páginas identificadas nas notas. O inglês foi comparação posterior, sem copiar sua redação; a exposição prévia a XXI,1-3 foi declarada.

Cada lote tem propostas anteriores à segunda conferência, aceitas/recusadas e aplicadas. A mesma sessão fez a segunda passagem como permitido pelo pedido; não se alega outro agente. Exigida correspondência única de cada trecho antes da escrita, com ensaio de falha no último item. As hipóteses de baixa confiança não entraram. A lista fixa cobriu conjunções, preposições e repetições, sufixos, relativo די, formas verbais, nomes, suplementos e relação entre análise e tradução. [Coerência por raiz](COERENCIA-FINAL.md); [nomes pendentes](NOMES-PARA-WALBER.md).

## Lotes e números

| Lote | Registros do lote | Propostas | Aplicadas | Recusadas | Evidência |
|---|---:|---:|---:|---:|---|
{tables}
| Total de propostas | 350 distintos | 348 | 333 | 15 | |

O complemento X reconferiu X,16, já contado no lote X-XIV. Trocas contam operações de campo, incluindo mais de uma operação na mesma linha: 90 no português, 123 nas notas, 119 nas análises e uma na transcrição. Não são 333 versos alterados. O original mudou somente em VI,19, para incorporar עד די ק já descrito na nota, pelos quatro passos F37 registrados no lote V-VII. Nenhum arquivo recebido de fonte ou dicionário foi alterado.

Marcas: 128 em 102 registros antes; 120 em 95 depois. Dezessete fechadas, nove novas. Fecha-se somente a dúvida sustentada pela evidência; referente ou continuação perdidos não foram preenchidos. Os índices históricos permanecem; posição atual está em ocorrência. Não foi implementado sistema de validação.

## Correções e recusas

Repostos e, preposições, pronomes e o numeral que continuava entre XIX,14-15; ajustados colchetes de palavras parcialmente restauradas. Análises que ainda descreviam traduções abandonadas foram identificadas como históricas e sincronizadas com seção corrente. Em XX,7, mãos voltou ao texto pela segmentação recebida; em X,16, o verbete efetivo de פילא sustentou embebida em óleo. Planta, descer e crescer foram confrontados por família e classe de palavra.

As quinze propostas recusadas estão nos arquivos aceitas.json de cada lote, com motivos individuais. Entre elas: trocar a pessoa de דבקתה sem prova suficiente; impor recompensa a אספרך; escolher uma única função de הא; substituir Tura por touro; fixar pobres para דאלין só por família próxima. Não houve harmonização com Gênesis, escolha doutrinal ou etimologia inventada.

## Entregas e limites

[Balanço atualizado](../../balanco.md), [HTML de estudo](../../1qapgen-leitura.html), [leitura fluida](../../1qapgen-leitura-fluida.html), Markdown por coluna e apêndice, análises, consultas, conferências e pendências sincronizados. A tabela de nomes do leitor foi conferida e conservada. Diário, progresso, glossário, catálogo e fila registram o estado; lições L091, L093, L094 e {lid} descrevem aprendizados com evidência e limites.

[Verificação final](verificacao-final.json): igualdade de todos os originais, traduções e notas entre dados, Markdown e estudo; 350 registros no leitor; pendências correspondentes às 120 marcas; reconstituição das trocas a partir do histórico; integridade das fontes e ausência de U+2014 nos arquivos conferidos. Esses testes não são aprovação filológica. Não houve inspeção visual final do HTML ou teste de celular. Fontes especializadas e revisão humana podem rever interpretações marcadas; nomes continuam sem decisão.

Os lotes originais de tradução permanecem no histórico. Revisão: 8ccf976 (I-II), 9205359 (V-VII), 9c7da73 (X-XIV), 3484410 (XV-XVII), a50be35 (XIX-XX), 2c14fb5 (XXI-XXII). O fechamento será o commit que inclui este relatório; seu hash não foi inventado antes do registro.
'''

balance=BOOK/'balanco.md';out[REV/'balanco-antes-fechamento.md']='Registro histórico arquivado em 10/12/2026. Os estados e números abaixo não são o balanço corrente.\n\n'+balance.read_text(encoding='utf-8')
out[balance]=f'''# Balanço: Gênesis Apócrifo, 1QapGen ar

Revisão do rascunho encerrada em 10/12/2026. Cobertura: as 17 colunas da edição e o apêndice 1Q20. Estado editorial: rascunho revisto; aprovação filológica integral de Walber, dúvidas e propostas onomásticas pendentes. Autorizar continuidade não aprovou cada leitura.

## Alcance e números atuais

350 registros, 307 com palavras e 43 sem palavra traduzível; 207 notas. Há 120 marcas [?] em 95 registros. Eram 128 em 102 antes desta revisão: dezessete marcas fechadas e nove novas. Intervalos e vestígios não são versos recuperados. III, IV, VIII, IX e XVIII não têm unidades próprias neste trecho da edição; não foram inventadas. O final de XXII está interrompido. Os fragmentos 1Q20 permanecem separados, sem encaixe demonstrado.

| Unidade | Registros | Com palavras | Notas | Marcas [?] | Registros com dúvida |
|---|---:|---:|---:|---:|---:|
{counttable}
| Total | 350 | 307 | 207 | 120 | 95 |

## Fonte, consultas e testemunho

Aramaico da Study Edition, segunda edição, 1999: p.28-48/PDF53-73 ímpares e p.26/PDF51 para o apêndice. Jastrow I-II, 1903, da pasta de dicionários, em imagens abertas nos verbetes e páginas identificados nas notas. Foram buscadas formas completas, bases sem afixos e remissões. Uma entrada confirma usos do dicionário, sem resolver automaticamente uma forma de Qumran.

O inglês adjacente serviu para omissões e comparação posterior, com exposição prévia declarada a XXI,1-3. Não foi origem do português nem fonte de redação copiada. A bibliografia de DJD I mencionada no apêndice é referência da edição, sem alegação de consulta ao volume. Não houve colação exaustiva de outros testemunhos ou mistura com Gênesis de Leningrado, Septuaginta ou traduções correntes. Fonte e dicionários foram preservados: [integridade e verificação](_trabalho/revisao/verificacao-final.json).

## Revisão, correções e rastreabilidade

348 propostas, 333 aplicadas e quinze recusadas: 90 trocas no português, 123 nas notas, 119 nas análises, uma na transcrição. Cada lote conserva proposta, evidência, confiança, segunda conferência e decisão. Os scripts exigiram correspondência única em memória antes da escrita e recusaram um último item inexistente no ensaio. A mesma sessão independente fez a segunda leitura; não se alega outro agente.

Repostos conjunções, relações preposicionais e pronomes; corrigidos tempo/número de verbos, segmentação e limites de restaurações. VI,19 recebeu עד די ק, já descrito na nota, pelos quatro passos F37; arquivos recebidos não mudaram. XX,7 conserva o que [é] de suas mãos; X,16, embebida em óleo, com Jastrow II p.1163/PDF480. As análises iniciais foram preservadas como históricas com uma seção corrente identificada. [Relatório final](_trabalho/revisao/RELATORIO-FINAL.md), com links de cada lote e recusas.

## Escolhas difíceis e pendências

Continuam abertas formas raras e nexos fragmentários em VI, XIII-XVII, geografia e nomes, rosto/nariz em XX,3, mão/mãos, broquel em XXII,31 e formas do apêndice. As 120 marcas têm original, proposta portuguesa e motivo nos arquivos de pendências, indexados em REVISAO-PENDENTE.md. São ocorrências, não necessariamente problemas independentes.

Não se inventaram sujeitos para deu-lhe em XXII,17, conteúdo para juramento de XX,30 ou continuação para XXII,34. Sombra e nudez conservaram imagens compreensíveis; nudez permanece literal com alternativas figurativas em nota. [Coerência por raiz](_trabalho/revisao/COERENCIA-FINAL.md) distingue espírito/vento/lado, planta/plantar, revelar/mostrar/informar e outras famílias sem uniformizar homógrafos indevidamente.

Os nomes continuam propostas. O arquivo de cinquenta entradas de XXI-XXII e a tabela de nomes do leitor foram conservados; outras entradas estão nas seções anteriores do glossário e da revisão pendente. Avram, Sarai, Darmesheq, Arnam, Shamiavd e as grafias variantes não foram normalizados pela Bíblia conhecida. [Pontos para Walber](_trabalho/revisao/NOMES-PARA-WALBER.md). Nenhuma etimologia ou coordenada nova foi aprovada.

## Decisões e lições para outros materiais

F21: documentação e lições; F23: acompanhamento; F28: dúvidas para outro projeto; F37: correção de transcrição; F53-F54: revisão e continuidade depois de I-II. Não foi criado sistema de validação nem iniciado outro livro. Ponytail já estava disponível para a parte técnica, sem instalação.

Além de L035-L041 do rascunho, a revisão registrou L091 (análises defasadas), L093 (forma e remissões do verbete), L094 (restauração que cruza limite de palavra) e {lid} (segmentação antes de declarar ausência). Cada lição aponta evidência, condição e limite; não muda uma regra editorial sem decisão de Walber. O [balanço anterior](_trabalho/revisao/balanco-antes-fechamento.md) foi arquivado com seus números históricos.

## Entregas e conferência

[Leitura em português](1qapgen-leitura-fluida.html), [estudo com aramaico e notas](1qapgen-leitura.html), dezessete Markdown e [apêndice](1q20-fragmentos.md). Dados, análises, consultas, conferências e pendências na pasta de trabalho; diário, progresso, glossário, catálogo e fila atualizados.

Todos os 350 pares original/português e as 207 notas correspondem entre dados, Markdown e estudo; o leitor contém todos os registros e as marcas. A aplicação foi reconstituída do histórico e as fontes conferidas por SHA-256. [Resultado verificável](_trabalho/revisao/verificacao-final.json). Não é validação linguística. Não houve inspeção visual final do HTML ou teste de celular nesta revisão. A revisão solicitada foi encerrada; a aprovação editorial e o futuro exame das dúvidas continuam com Walber.
'''

add(ROOT/'PROGRESSO.md',f'''## Gênesis Apócrifo: revisão encerrada em 10/12/2026

17 colunas e apêndice 1Q20 revistos: 350 registros, 307 com palavras, 207 notas. 348 propostas, 333 aplicadas, quinze recusadas; 90 trocas no português, 123 nas notas, 119 nas análises e uma na transcrição. Marcas: 128 em 102 registros antes, 120 em 95 depois; dezessete fechadas e nove novas. Apêndice: quinze trocas, uma recusa, nove marcas; complemento X,16: três trocas e uma marca fechada. [Relatório final]({reportref}), [balanço]({rootref}balanco.md), [HTML]({rootref}1qapgen-leitura-fluida.html). Lições e pendências registradas; nomes e aprovação filológica continuam pendentes. Nenhum livro novo iniciado.''')
add(ROOT/'DIARIO.md',f'''## 10/12/2026: fechamento da revisão de 1QapGen

Retomado o ponto já executado em 09/12: apêndice e complemento X,16 aplicados após propostas e segunda passagem, na mesma sessão independente, sem outro agente. O apêndice teve 23 registros e nove notas, dezesseis propostas, quinze aplicadas e uma recusada; marcas de oito em seis registros para nove em sete. A nova marca de 1ii,7 explicita de/que após ato. Formas raras e lacunas permanecem documentadas nas notas com páginas efetivamente abertas; referências históricas são identificadas.

O complemento X,16 localizou פילא em Jastrow II p.1163/PDF480, forma de permeado/embebido: embebida em óleo, três trocas aceitas em português, análise e nota. Fecha 1QAPGEN-X-16-2; נשיפא continua [?]. O original p.32/PDF57 e o verbete foram reabertos depois das propostas. A fonte recebida não mudou.

Fechamento atual: 350 registros, 207 notas, 348 propostas, 333 aplicadas e quinze recusadas; 120 marcas em 95 registros, antes 128 em 102. Atualizados balanço, relatórios finais, revisão pendente, glossário, progresso, catálogo, fila e {lid}; balanço anterior arquivado. Nomes mantidos sem decisão; tabela do leitor conferida e conservada. As alterações de Jubileus e fontes coptas pertencem a outro trabalho e não integram este fechamento.

HTML de estudo e leitura fluida regenerados; estante atualizada. A conferência final cobre correspondência de cada original, português e nota; marcadores e pendências; aplicação reconstituída do histórico; fontes por hash; UTF-8 e ausência de U+2014 nos arquivos conferidos. [Resultado]({rootref}_trabalho/revisao/verificacao-final.json). Não é aprovação filológica e não se alega inspeção visual do HTML ou teste de celular. As hipóteses de baixa confiança ficaram recusadas. [Relatório final]({reportref}).''')
for name in ['CATALOGO.md','FILA.md']:
 add(ROOT/name,f'''## Gênesis Apócrifo: estado após revisão, 10/12/2026

Revisão das 17 colunas e do apêndice concluída pelo escopo F53-F54. 350 registros, 207 notas; 120 marcas [?] em 95 registros, antes 128 em 102. O rascunho revisto continua sem aprovação filológica ou onomástica de Walber. [Leitura em HTML]({rootref}1qapgen-leitura-fluida.html), [balanço]({rootref}balanco.md), [relatório final]({reportref}). As contagens anteriores são históricas; nenhum novo livro foi iniciado por esta revisão.''')
fil=ROOT/'FILA.md';old='| D | Gênesis Apócrifo | 1QapGen | Rascunho da cobertura disponível concluído em 07/12/2026: 17 colunas e apêndice 1Q20, HTML e balanço. Revisão futura/aprovação pendentes. |';assert out[fil].count(old)==1
out[fil]=out[fil].replace(old,'| D | Gênesis Apócrifo | 1QapGen | Rascunho revisto em 10/12/2026: 17 colunas e apêndice, 350 registros, 207 notas, 120 marcas em 95 registros. HTML e balanço atualizados; dúvidas, nomes e aprovação de Walber pendentes. |')

ger=ROOT/'ferramentas/gerar-html-1qapgen.py';gt=ger.read_text(encoding='utf-8')
status='<p class="status"><strong>Rascunho revisto.</strong> Revisão das 17 colunas e do apêndice 1Q20 encerrada em 10/12/2026. Há 120 marcas de dúvida em 95 registros. Aprovação filológica e propostas onomásticas de Walber pendentes.</p>'
gt,n=re.subn(r'<p class="status">.*?</p>',lambda m:status,gt,count=1);assert n==1;out[ger]=gt
assert all('\u2014' not in s for s in out.values())
for p,s in out.items():write(p,s)
dump(REV/'resumo-final.json',dict(encerramento='10/12/2026',lotes=stats,propostas=348,aplicadas=333,recusadas=15,campos=dict(field),tipos=dict(types),registros=350,com_palavras=307,sem_palavras=43,notas=207,antes_marcas=128,antes_registros_com_duvida=102,marcas=120,registros_com_duvida=95,fechadas=17,novas=9,licao=lid,base_historica=base,estado='rascunho revisto; aprovação filológica e nomes pendentes'))
dump(REV/'marcas-fechadas.json',closed)
module(ger,'estudo_final').generate()
m=module(ROOT/'ferramentas/leitura-fluida/gerar.py','fluido_final');fichas=read(ROOT/'ferramentas/leitura-fluida/livros.json')
for f in fichas:
 if f['id']=='1qapgen':m.gera_livro(f)
 else:f['_conta']=f"{len(list((ROOT/f['pasta']).glob(f['dados'][0])))} {f['unidade_plural']}"
m.gera_estante(fichas)
print('Documentação final gravada; leitores regenerados;',lid,'registrada. Executar verificar-final.py antes do commit.')

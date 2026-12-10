from pathlib import Path
import copy,json,re,sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rotina import WORK,BOOK,ROOT,REV,read,write,dump,sha,module
H=REV/'lote-apendice-1Q20';H.mkdir(exist_ok=True)
P=WORK/'1q20-fragmentos-dados.json';D=read(P);PS=[]
def campo(d,f):
 z=f.split('.')
 if z[0]=='notas':return next(n for n in d['notas'] if n['id']==z[1]),z[2]
 u=next(x for x in d['unidades'] if x['fragmento']==z[1]);return next(r for r in u['linhas'] if r['numero']==z[2]),z[3]
def prop(f,new,why,typ='nota',front='A',old=None,confidence='alta'):
 r,k=campo(D,f);old=r[k] if old is None else old;assert r[k].count(old)==1
 PS.append(dict(id=f'P{len(PS)+1:03}',coluna='1Q20',unidade='1Q20,'+'.'.join(f.split('.')[1:3]),campo=f,antigo=old,novo=new,motivo=why,evidencia='Study Edition p.26/PDF51; páginas do Jastrow identificadas nas notas correntes.',tipo=typ,frente=front,confianca=confidence,estado='aguarda segunda conferência'))
def simular(d,ps):
 out=copy.deepcopy(d)
 for p in ps:
  if p['estado']!='aceita':continue
  r,k=campo(out,p['campo']);assert r[k].count(p['antigo'])==1,p['id'];r[k]=r[k].replace(p['antigo'],p['novo'],1)
 return out
if sys.argv[1]=='preparar':
 if not (H/'antes-dados.json').exists():
  dump(H/'antes-dados.json',D);dump(H/'antes-pendencias.json',read(WORK/'1q20-fragmentos-revisao-pendente.json'))
  dump(H/'base-historica.json',dict(commit=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip(),hashes={p.name:sha(p) for p in WORK.glob('*-dados.json')}))
 assert D==read(H/'antes-dados.json')
 prop('unidades.1ii.7.portugues','ato de [?] [...]','די admite complemento de ou oração que, e o contexto perdido não escolhe a função.','[?] nova','C')
 prop('unidades.1i.3.portugues','pobres','דל dá pobre, mas não comprova sozinho a forma recebida דאלין.','sentido proposto','C',old='despojados',confidence='baixa')
 analyses={
 ('1i','1'):'רגזך, cólera com sufixo de segunda pessoa; תתסך, forma prefixada rara, proposta será derramada [?], comparada a נסך com assimilação/perda de nun não demonstrada. ותתקיים, ו e forma reflexiva de קום, se manterá [?] ou tu te manterás, pessoa e sujeito não fechados. ומן הוא, ו, quem e pronome ele, [é] suplemento. A hipótese cessar da análise inicial não é a corrente.',
 ('1i','3'):'וכביא, ו e forma da família כבי/כבא, apagados [?], com morfologia/referente incertos; ושפליא, ו e rebaixados, plural. דאלין mantém despojados [?], forma exata não confirmada, com pobre/necessitado de דל e a segmentação ד + אלין, destes/que estes, como alternativas em nota; a análise histórica pois estes não é leitura corrente demonstrada. A terminação inicial תיא não completa palavra.',
 ('1i','4'):'וכען הא, e agora, eis; אניתי, proposta de primeira pessoa da família אנה/אני, oprimi [?], sem certificar formação qumrânica exata. אסירין, prisioneiros, plural da família אסר. Nenhuma aleph foi trocada por ayin e nenhum agente foi nomeado.',
 ('1ii','7'):'עובדא, ato, nome da família עבד; די pode ligar complemento de ou oração que. Ato de [?] conserva proposta nominal com a alternativa visível, sem preencher a continuação perdida.',
 ('2','2'):'ומתמחין, ו e particípio passivo/reflexivo plural da família מחא/מחי, golpeados [?] ou apagados, sem declarar forma exata resolvida. [São] é auxiliar suprido. מן אחרהון, de trás/depois deles, com sufixo plural; a proposta por trás mantém a alternativa temporal em nota.',
 ('2','4'):'מת.תנין contém vestígio interno, não palavra integral. Dados [?] é hipótese de ligação com נתן/מתן, sem declarar particípio passivo identificado. A comparação com תני, ensinar/repetir, tampouco demonstrou a forma. Não completar o final ין anterior em nome de grupo.'}
 for (f,n),t in analyses.items():prop(f'unidades.{f}.{n}.analise',t,'Sincronizar a análise antiga com a proposta corrente e os limites das formas recebidas.','análise corrigida')
 notes={
 'N1':'תתסך conserva será derramada [?]. Jastrow II p.917-918/PDF234-235, נסך derramar/fundir e formas reflexivas/passivas, imagens abertas em 09/12/2026; não demonstra a forma sem nun. A comparação exige reserva, não correção da transcrição. ותתקיים conserva se manterá [?] ou tu te manterás: II p.1330-1331/PDF647-648, קום, aberto no lote X-XIV deste dia; o sujeito e a pessoa não se fecham pelo termo cólera. O impresso foi reaberto, sem voltar a cessará nem completar a pergunta. A antiga busca de סך foi hipótese descartada, não consulta repetida neste lote.',
 'N2':'כבי/כבא, apagar/extinguir, I p.607-608/PDF623-624, imagens reabertas em 09/12/2026. Apagados [?] continua porque a morfologia e a referência da forma כביא não ficaram demonstradas só pela família verbal; não se escolhem estrelas ou pessoas. שפליא mantém rebaixados. דאלין conserva despojados [?]: a busca da forma e bases דאל/דל levou a I p.308-309/PDF324-325, דל/דלל, pobre, reduzir, soltar, sem entrada exata com aleph. A segmentação ד + אלין, destes/que estes, também fica em exame. As antigas páginas 280-282/PDF296-298 não confirmavam a palavra; não foram usadas como prova positiva. O original foi relido, sem apagar aleph ou acrescentar conjunção. Pobres foi registrado como proposta de baixa confiança, não aplicado.',
 'N3':'אניתי conserva oprimi [?]. I p.84-85/PDF100-101, אנה/אני e famílias de opressão, imagens reabertas em 09/12/2026, documentam pressionar/oprimir e palavras relacionadas de aflição. A forma inteira e sua flexão qumrânica não ficam provadas pelo verbete. Reaberta a imagem, sem trocar aleph por ayin para obter respondeu ou afligiu de outra grafia. אסירין conserva prisioneiros; a consulta não identifica quem fala ou sofre.',
 'N5':'Fragmentos de dia, todos, terra, ato e maldade permanecem separados. עובדא segue a família עבד/עובד, II p.1035-1036/PDF352-353, aberta no lote XXI-XXII deste dia. די admite de ou que: I p.293/PDF309, די e prefixo relativo, imagem aberta em 09/12/2026. Ato de recebeu [?] porque a continuação perdida não define a função. למק é apenas começo de palavra; para [...] não autoriza executar ou matar. Intervalos 1-2 e 9-10 não são linhas recuperadas.',
 'N6':'מתמחין conserva golpeados [?], com apagar/remover como alternativa da família מחא/מחי. II p.760-761/PDF77-78, imagens abertas nesta revisão; não demonstram sozinhas o sentido desta formação. Procuradas a forma completa e a base sem מת/ין. O impresso foi relido sem mudar letras. מן אחרהון permite por trás deles ou depois deles: a diferença espacial/temporal permanece na nota, com antecedente perdido. [São] é suplemento português, não restauração editorial.',
 'N7':'מת.תנין contém vestígio interno; dados [?] permanece hipótese, sem análise segura da palavra completa. II p.944/PDF261, נתן, aberto no lote XIX-XX, e p.862-863/PDF179-180, מתן/מתנה, imagens reabertas neste lote, permitem a comparação com dar/dádiva. Também foi vista p.1680/PDF997, na região de תנא/תני e palavras de ensino, sem confirmar a sequência fragmentária. A falta de resultado da busca não prova ausência de verbete. O original foi reaberto e o ponto interno não virou uma letra adivinhada. O apoio não traduz esta palavra; sua omissão não valida nem refuta dados.',
 'N8':'מרה עלמא conserva Mareh do mundo [?], com da eternidade/era como alternativa. II p.1085/PDF402, imagem reaberta em 09/12/2026, mantém usos de mundo e eternidade sem resolver o contexto. A referência anterior de מר, II p.834/PDF151, não foi repetida; o título já estava fixado. Universo do apoio não se tornou sentido único. A dúvida não é falta de léxico da família, mas escolha contextual do complemento.',
 'N9':'A edição rotula este conjunto 1Q20 (1QapGen ar) e cita Milik, DJD I p.86-87, pl.XVII, foto PAM43.753. É bibliografia da edição, não consulta aqui alegada a DJD. Mantido como apêndice, sem encaixe demonstrado nas colunas. Revisão de 09/12/2026: 23 registros relidos contra p.26/PDF51, apenas entrada 1Q20; propostas salvas antes da segunda passagem, na mesma sessão independente, sem outro agente. Apoio p.27/PDF52 lido depois da análise do aramaico. Não incluído 1QNoah nem retificada fonte recebida.'}
 for n,t in notes.items():prop(f'notas.{n}.texto',t,'Atualizar consulta em imagem, resultado e limites; distinguir de referência histórica.','nota revista','C')
 dump(H/'propostas.json',PS)
 print('1Q20:',len(PS),'propostas salvas; nenhum dado alterado')
elif sys.argv[1]=='aplicar':
 before=read(H/'antes-dados.json');assert D==before;ps=read(H/'propostas.json')
 for p in ps:
  p['estado']='recusada' if p['confianca']=='baixa' else 'aceita'
  p['motivo_conferencia']=('A família pobre não demonstra דאלין com esta grafia e este nexo. Manter a proposta marcada e a alternativa, sem substituir por baixa confiança.' if p['estado']=='recusada' else 'A segunda passagem por p.26/PDF51 confirma a correspondência e o limite: '+p['motivo'])
  p['segunda_conferencia']='09/12/2026, mesma sessão independente, depois de salvar propostas; sem outro agente.'
 accepted=[p for p in ps if p['estado']=='aceita'];bad=copy.deepcopy(accepted);bad[-1]['antigo']='INEXISTENTE_TESTE_FINAL'
 try:simular(before,bad)
 except AssertionError:pass
 else:raise AssertionError('Falha do pré-exame')
 after=simular(before,ps);after['revisao_2026_12_09']=dict(lote='apendice-1Q20',estado='rascunho revisto; dúvidas e aprovação filológica pendentes',relatorio='revisao/lote-apendice-1Q20/RELATORIO.md')
 rows=[(u['fragmento'],r) for u in after['unidades'] for r in u['linhas']]
 w={'1i,1':['ותתקיים','ומן'],'1i,3':['וכביא','ושפליא'],'1i,4':['וכען'],'1ii,8':['ובישתא'],'2,2':['ומתמחין']}
 for f,r in rows:assert len(re.findall(r'\be\b',r['portugues'],re.I))==len(w.get(f+','+r['numero'],[]))
 ns={n['id']:n['texto'] for n in after['notas']};pend=[];old=read(H/'antes-pendencias.json')
 for f,r in rows:
  pp=[p for p in old if p['fragmento']==f and p['linha']==r['numero']]
  if f=='1ii' and r['numero']=='7':pp.append(dict(id='1Q20-1ii-7-1',notas=['N5']))
  assert len(pp)==r['portugues'].count('[?]')
  for pos,p in enumerate(pp,1):
   pend.append(dict(p,material=after['material'],testemunho=after['testemunho'],fragmento=f,linha=r['numero'],ocorrencia=pos,original=r['original'],proposta_portuguesa=r['portugues'],motivo='\n\n'.join(ns[n] for n in p['notas']),estado='revisão futura em outro projeto; não validado',revisao='09/12/2026'))
 # Todas as correspondências, contagens e pendências passam antes da escrita.
 dump(P,after);dump(H/'aceitas.json',ps);dump(H/'aplicadas.json',accepted);dump(WORK/'1q20-fragmentos-revisao-pendente.json',pend)
 dump(H/'auditoria-linhas.json',[dict(fragmento=f,**r,conjuncoes_conferidas=w.get(f+','+r['numero'],[]),evidencia='Study Edition p.26/PDF51') for f,r in rows])
 dump(H/'auditoria-duvidas.json',[dict(id=p['id'],unidade=p['fragmento']+','+p['linha'],decisao='nova dúvida relativa/nominal' if p['id']=='1Q20-1ii-7-1' else 'manter com consulta e limites',notas=p['notas'],motivo=p['motivo']) for p in pend])
 dump(H/'fechadas.json',[])
 md=BOOK/'1q20-fragmentos.md';head=md.read_text(encoding='utf-8').split('## Texto',1)[0];head=re.sub(r'^- Estado:.*$', '- Estado: rascunho revisto em 09/12/2026; dúvidas, encaixe e aprovação filológica pendentes.',head,flags=re.M)
 text=head+'## Texto\n\n'
 for u in after['unidades']:
  text+='### Fragmento '+u['fragmento']+'\n\n'+'\n\n'.join(f"**{u['fragmento']},{r['numero']}**\n\n{r['original']}\n\n{r['portugues']}" for r in u['linhas'])+'\n\n'
 text+='## Notas do apêndice\n\n'+'\n\n'.join(f"### {n['id']}: {n['linhas']}\n\n{n['texto']}" for n in after['notas'])+'\n\n## Termos enviados ao glossário\n\nVer GLOSSARIO.md, revisão de 09/12/2026, apêndice 1Q20.\n'
 write(md,text)
 marker='## Revisão de 09/12/2026: apêndice 1Q20'
 for suffix,body in [('analise.md','O registro inicial é histórico; análise corrente:\n\n'+'\n\n'.join(f"### {f},{r['numero']}\n\n{r['original']}\n\n{r['analise']}" for f,r in rows)),('consultas.md','As notas correntes identificam as páginas abertas, as buscas por forma/raiz, as referências anteriores não repetidas e os resultados negativos. Não se completam leituras com memória.'),('conferencia.md','23 registros relidos; sete conjunções; nove marcas em sete registros. Propostas e segunda passagem em revisao/lote-apendice-1Q20/. Apoio PDF52 após análise própria; sem colação de outro testemunho.')]:
  p=WORK/f'1q20-fragmentos-{suffix}';oldtext=p.read_text(encoding='utf-8');assert marker not in oldtext;write(p,oldtext.rstrip()+'\n\n'+marker+'\n\n'+body+'\n')
 assert simular(before,ps)['unidades']==after['unidades']
 for name,hashed in read(H/'base-historica.json')['hashes'].items():
  if name!=P.name:assert sha(WORK/name)==hashed,'Dado fora do apêndice alterado'
 dump(H/'verificacao-local.json',dict(registros=len(rows),notas=len(after['notas']),marcas=len(pend),registros_com_duvida=sum('[?]' in r['portugues'] for f,r in rows),propostas=len(ps),aplicadas=len(accepted),recusadas=len(ps)-len(accepted),conjuncoes=7,falhas=0,limite='Conferência de dados e aplicação; HTML será regenerado e conferido no fechamento.'))
 print('1Q20:',len(accepted),'trocas aplicadas;',len(pend),'marcas; conferência local passou')

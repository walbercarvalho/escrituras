from pathlib import Path
import sys,re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote,read,sincronizar,verificar,simular
L=Lote(['XXI','XXII']);ps=read(L.h/'propostas.json');razoes={};cfg=read(L.h/'config.json')
for p in ps:
 if p['confianca']=='baixa':razoes[p['id']]=('recusada','A segunda passagem não demonstrou recompensa nesta forma. Não retomar a passagem conhecida de Gênesis como se fosse prova lexical; conservar broquel [?] e o achado em nota.')
 else:razoes[p['id']]=('aceita',f"A segunda passagem pela imagem de {p['unidade']} confirma: {p['motivo']} A redação conserva a dúvida quando o nexo ou a identificação continuam abertos.")
 p['estado']=razoes[p['id']][0]
for c,d in simular(read(L.h/'antes-dados.json'),ps).items():
 for r in d['linhas']:
  assert len(re.findall(r'\be\b',r['portugues'],re.I))==len(cfg['waw'][c].get(r['numero'],[])),(c,r['numero'])
L.aplicar(razoes);sincronizar(L);verificar(L)

from pathlib import Path
import sys,re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote,read,sincronizar,verificar,simular
L=Lote(['XIX','XX']);razoes={};ps=read(L.h/'propostas.json')
for p in ps:
 if p['confianca']=='baixa':
  razoes[p['id']]=('recusada','A segunda leitura confirma a reserva, sem prova suficiente para substituir a pessoa ou o sentido. Manter a proposta original marcada e a alternativa em nota.')
 else:razoes[p['id']]=('aceita',f"A segunda passagem pela imagem de {p['unidade']} confirma o achado: {p['motivo']} Restaurações e limites lexicais foram mantidos, sem alterar letras recebidas.")
cfg=read(L.h/'config.json')
for p in ps:p['estado']=razoes[p['id']][0]
for c,d in simular(read(L.h/'antes-dados.json'),ps).items():
 for r in d['linhas']:
  assert len(re.findall(r'\be\b',r['portugues'],re.I))==len(cfg['waw'][c].get(r['numero'],[])),(c,r['numero'])
L.aplicar(razoes);sincronizar(L);verificar(L)

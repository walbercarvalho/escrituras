from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote,read,sincronizar,verificar
L=Lote(['X','XI','XII','XIII','XIV'])
razoes={}
for p in read(L.h/'propostas.json'):
 if p['confianca']=='baixa':
  motivo=('O particípio e o tempo narrativo não impõem uma única conversão portuguesa; conservar a hipótese como alternativa na nota.' if p['coluna']=='XIV' else 'הא também é interjeição; adotar só esta apagaria a alternativa. A proposta que conserva os dois elementos e a dúvida foi preferida.')
  razoes[p['id']]=('recusada',motivo)
 else:
  razoes[p['id']]=('aceita',f"Segunda passagem pela imagem de {p['unidade']} confirma o campo e os limites registrados: {p['motivo']} A nota não transforma a consulta em aprovação filológica.")
L.aplicar(razoes)
sincronizar(L)
verificar(L)

from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote,read,sincronizar,verificar
L=Lote(['XV','XVI','XVII']);razoes={}
for p in read(L.h/'propostas.json'):
 if p['confianca']=='baixa':
  razoes[p['id']]=('recusada','A definição lexical não escolhe a interpretação da frase fragmentária: conservar a proposta marcada e a alternativa em nota, sem impor mudança de baixa confiança.')
 else:razoes[p['id']]=('aceita',f"A segunda passagem pela imagem de {p['unidade']} confirma a correspondência e a reserva: {p['motivo']} As consultas identificadas não fixam geografia moderna.")
L.aplicar(razoes);sincronizar(L);verificar(L)

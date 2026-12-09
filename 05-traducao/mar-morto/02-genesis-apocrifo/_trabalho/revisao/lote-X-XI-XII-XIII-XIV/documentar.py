from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote
from documentacao import documentar
L=Lote(['X','XI','XII','XIII','XIV'])
documentar(L,
resumo='''- Repostos os e de XI,12, XI,16, cinco nomes de XII,12 e XIII,17; preposições de X,14-15, XI,16 e XIV,11 e o pronome lhe de XII,10. Nenhuma forma onomástica alterada.
- XII,9: era saiu dos colchetes porque הואת está escrito. A proposta de nascimento passivo conserva a lacuna e [?]; XII,15 explicita possível objeto bebê-lo [?], com alternativa de infinitivo ampliado.
- XIV,11 e 17: fechadas apenas as dúvidas lexicais madeira e à esquerda, Jastrow I p.99/PDF115 e II p.1591/PDF908. Não se recuperam nexos ou orientação geográfica perdidos.
- X,12: desceu [?] fica mais próximo de נחת que pousou; XIV,13 usa planta como I,1/II,15. XIV,16 restitui o singular entrou [?], sem fazer dos dois filhos um sujeito plural demonstrado.
- X,1 ganhou marca para filhos de/meus filhos. XIII,13 conserva duas partículas ארו הא como eis, eis [?], admitindo também eis esta. Não se apagou uma palavra para alisar a frase.
- נשיפא/פילא, כומרא, מתבונך, משגית e as construções da visão permanecem duvidosas; as buscas exatas e por bases, imagens e limites estão nas notas. Nenhuma transcrição foi retificada.
- Análises defasadas foram sincronizadas. Recusadas a conversão obrigatória de aspecto em XIV,10 e a leitura única esta de XIII,13. Apoio p.33,35,37/PDF58,60,62 confrontado depois do aramaico, sem harmonizar a genealogia.''',
glossario='''- נחת, X,12: desceu [?], aproximando de desci em XII,8; a dúvida recai na construção/concordância, não se declara forma resolvida.
- נצבת, XIV,13: planta, como I,1/II,15, Jastrow II p.927/PDF244. נצבת verbal de XII,13 continua plantei; classe de palavra distingue os usos.
- אעא, XIV,11: madeira, dúvida lexical fechada, I p.99/PDF115. שמאל, XIV,17: esquerda, II p.1591/PDF908; norte permanece interpretação não imposta.
- קאם: estava de pé em XIV,9 e permanece em XIV,14, pela diferença de complemento espacial e duração; II p.1330-1331/PDF647-648.
- ארו הא: dois termos em XIII,13, eis, eis [?], com esta como alternativa de הא, I p.116,328/PDF132,344. Não converter a alternativa em regra geral.
- נשיפא/פילא, כומרא e משגית continuam sem identificação exata demonstrada pelas famílias consultadas. O resultado do localizador não prova ausência de verbete.''',
coerencia='''Confrontadas as famílias solicitadas com a concordância da revisão inicial e os dados correntes: רז, mistério (sem confundir ארז, cedro); רעות, vontade ou associação lexical contextual; קושט, verdade; רוח, vento/espírito conforme contexto; נצב, planta/plantar por classe gramatical; חסד, bondade; חוי, mostrar/revelar por construção; עין, olho/fonte conforme referente. Neste lote mudam נחת e o nome נצבת. As demais diferenças de voz, número ou regência não exigem trocar toda ocorrência por uma palavra fixa.

Broto/salgueiro continua proposta lexical, não decisão de espécie. Noach, Hurarat, Lubar, os nomes de XII e os títulos conservam as propostas anteriores. O relatório não pede aprovação coletiva nem fixa etimologias novas.''',
proximo='XV-XVII')

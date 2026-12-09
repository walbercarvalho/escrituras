from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote
from documentacao import documentar
L=Lote(['XV','XVI','XVII'])
documentar(L,
resumo='''- XVI,9: ao recebeu colchetes, porque a lamed é parte da raiz de língua; מן foi restituído em de entre eles, sem verbo de percurso inventado. Braço [de mar] e cabeceira da nascente continuam [?].
- XVI,11: fechada a dúvida lexical de águas do grande mar, com מי construto documentado em Jastrow II p.775/PDF92; isso não identifica o mar nem resolve o mapa.
- XVI,14 e XVII,8: preposição repetida para seus filhos e direção para sua cabeça restituídas. XVII,15 conserva os dois dativos de repartiu-lhe e deu a ele. XVII,17 conserva o relativo que [estão] junto a, sem alterar Lud.
- Análises de להון em XV,9 e יתה em XV,13, já superadas nas notas, foram sincronizadas. Ilha singular de XVII,13 e דיליד de XVII,17 foram atualizados só na análise, sem retificar original.
- Passarão, maioria, perversidade, seio, ilha/ilhas, braço e Tura mantêm as reservas documentadas. Reabertas as imagens e famílias do Jastrow indicadas nas notas; verbete semelhante ou falta de resultado OCR não valida a proposta.
- Recusadas afastar-se-ão como sentido obrigatório de XV,9 e do touro como substituição obrigatória de Tura. Apoio PDF62,64 confrontado depois do aramaico; nenhuma colação de outro testemunho.''',
glossario='''- מי ימא רבא, XVI,11: águas do grande mar, sem dúvida lexical, Jastrow II p.775/PDF92, forma construta מי; a mesma família conserva águas em XVI,15 e XVII,7.
- לשן/לשנא: língua, proposta geográfica braço [de mar] [?], com faixa/entrada como alternativas, II p.720/PDF37. A lamed radical de XVI,9 não é uma preposição conservada; [ao] é suplemento.
- יסורון, XV,9: passarão [?], alternativas de afastar-se/remover e correção, II p.969/PDF286 e I p.583/PDF599. משגיתהון mantém maioria [?], sem forma exata comprovada pela família quantitativa.
- אתא/יתה, XV,11 e 13: vir, com forma prefixada, I p.132/PDF148. A análise de pronome acusativo não é a corrente.
- מחען e נגאותא continuam sem identificação exata demonstrada; a ilha de XVII,13 continua proposta singular [?]. Não se fixou espécie de território nem nome moderno.''',
coerencia='''Mantidos רז como mistério, קושט como verdade e נצב como planta/plantar segundo a classe de palavra; רעות e חסד não têm ocorrência lexical nova neste lote. חוי não foi confundido com חזה ver, e os verbos de visão permanecem distintos de revelar. עין em XVI,9 e 17 conserva fonte/nascente como proposta contextual, com a construção aberta, sem impor olho. רוח não tem ocorrência nova aqui.

Nomes: Tinah, Gadira, Tura, Chiddeqel, Amana, Lud e os nomes dos filhos conservam as propostas anteriores. גמר/גומר e משך/משוך permanecem grafias diferentes na fonte, sem harmonização da transcrição nem aprovação onomástica nova.''',
proximo='XIX-XX')

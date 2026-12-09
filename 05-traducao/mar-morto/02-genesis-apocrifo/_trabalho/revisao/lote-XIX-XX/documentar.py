from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote
from documentacao import documentar
L=Lote(['XIX','XX'])
documentar(L,
resumo='''- XIX,7: restituído em de ב[שם]. XIX,24-25 e XX,12: relações repetidas e conjunções preservadas; XVII não foi reaberto para alterar dados neste lote.
- XIX,12,18,23,24 e XX,31: marcadas palavras dependentes de letras restauradas, incluindo passei, temo, muito, Mitsrayin e ouro. Toda a coluna XIX foi relida por esse padrão repetido. Nenhuma letra de fonte recebida foi retificada.
- O numeral חדא foi restituído em XIX,15, mantendo a quebra palmeira / uma entre 14 e 15. XIX,23 conserva em si mesma; XX,20 explicita a retomada pronominal do espírito e XX,25 o objeto na, a Sarai.
- XX,7: corrigida a segmentação ודלידיהא para e o que [é] de suas mãos. A nota anterior afirmava erroneamente que mãos não estava escrito. Jastrow I p.563-564/PDF579-580 foi aberto; retirado tudo, que não corresponde a כול nesta expressão, e fechada a marca sem acrescentar fazem.
- XIX,8 recebeu marca para a pessoa de דבקתה; XX,9 recebeu marca para לעובע, não identificado pela família pesquisada. Passar a não alcançaste e interpretar ויתוך como desprender-se foram propostas recusadas por baixa confiança.
- Análises e notas foram sincronizadas, inclusive clamou, benefício, silêncio e formas citadas de maneira diferente da transcrição. Os termos de doença e mão/mãos continuam marcados quando a consulta não fecha a forma ou o contexto.
- Apoio PDF64,66,68 confrontado depois do aramaico. Há exposição incidental ao início de XXI no final de PDF68, também declarada no rascunho anterior; não se alegará leitura cega dessa coluna.
- O quadro de conjunções registra todos os e conferidos, incluindo dois e já supridos em colchetes em XX,28-29, identificados expressamente como suplementos sem ו próprio. Eles não foram tratados como palavras conservadas no aramaico.''',
glossario='''- ודלידיהא, XX,7: e o que [é] de suas mãos, segmentação ו + ד + ל + ידיהא, sem כול e sem verbo fazem. Jastrow I p.563-564/PDF579-580, imagens abertas. A marca dessa expressão fechou.
- יד/ידי, XX,22 e 29: mão [?], com mãos como alternativa de número, mesmas páginas. O reconhecimento da família não resolve a grafia do número nesta passagem.
- ראשי, XIX,12: braços [?] do rio, com cabeceiras como alternativa, II p.1437/PDF754, cabeça/ponta/início. עול, entrar, II p.1050/PDF367, sustenta a base de minha entrada [?], não o nexo temporal inteiro.
- שרי: começar em XIX,22 [?] e acampar em XX,34 [?], II p.1630/PDF947. O nome Sarai é homógrafo, sem identidade lexical com o verbo.
- תגר, XX,10: obter benefício [?], II p.1646-1647/PDF963-964, distinguindo o homógrafo de disputa. מכדש, ויתוך e שחלניא permanecem propostas lexicais não comprovadas na forma exata pelas famílias consultadas.
- דבקתה, XIX,8: pessoa em aberto; a grafia não foi alterada. לעובע, XX,9: hipótese procurar trazê-la [?], com nota de que דברהא também admite verbo finito.''',
coerencia='''רז não deve ser contado dentro de ארז, cedro do sonho, nem בתוך פרזלא, ferro. קושט em XIX,25 permanece verdade; חכמתא e טבתא continuam sabedoria e bondade, sem forçar טבתא para a raiz חסד, que não ocorre aqui. חוית de XIX,19 continua mostrei, em construção de exposição da interpretação, com revelar como família próxima; חזה de ver não foi fundido com esse verbo.

רוח mantém espírito no relato do agente que aflige e vento no sonho de XIII: diferença contextual registrada, sem normalizar todos os usos. נגדת de viagem e נגדיא de açoite não receberam o mesmo sentido por mera identidade de consoantes. Nomes Avram, Sarai, Lot, Hagar, Chirqanosh, Karmona, Paro e Tsoan permanecem propostas anteriores, sem aprovação onomástica nem identificação moderna nova.''',
licao='Uma letra restaurada pode exigir colchetes em toda a palavra portuguesa\nEm XIX,12,18,23,24 e XX,31, o rascunho marcava só a conjunção ou a palavra anterior, deixando passei, temo, muito, Mitsrayin ou ouro como se estivessem integralmente conservados. As imagens p.38-42/PDF63-67 mostram que a restauração alcança letras dessas palavras. Uso: conferir os limites dos colchetes letra por letra antes de marcar a palavra portuguesa inteira, sobretudo quando o colchete cruza espaço. Limite: os colchetes portugueses indicam dependência de restauração parcial, não perda total do vocábulo; a fonte original preserva o alcance exato.',
proximo='XXI-XXII; correção complementar de X,16 registrada para depois dos lotes principais')

from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote
from documentacao import documentar
L=Lote(['XXI','XXII'])
documentar(L,
resumo='''- Repostos os e das direções em XXI,9, dos aliados em XXI,21, das cinco ações em XXII,4 e dos anos em XXII,28. Dativos e relações locativas preservados em XXI,1-2,6,8,17,19,26.
- XXI,16: [junto] marca a dalet restaurada em לי[ד]. XXII,34: [me herdará] marca a restauração do prefixo verbal, não apenas o objeto me. XXII,33: a negativa não fica fora dos colchetes, só [tenho] é suplemento; o texto corrente foi conferido com לא conservado.
- XXII,11-12 e 24-25: todos os cativos corrige a concordância portuguesa, mantendo o coletivo aramaico. XXII,4 restitui o perfeito prosseguiram. XXII,29 tem cresceram, plural ativo, e מן comparativo de bens, com a dúvida de dobros/múltiplos ainda marcada.
- Sete marcas lexicais fechadas: foi mau para mim, esquerda em XXI e XXII, mar de juncos, carvalhos, grande vale e nu. Notas conservam alternativas de orientação, imagem figurativa e limites botânicos/geográficos; não se decidiram mapas ou nomes.
- Localizados os verbetes de כהן, sacerdote, I p.615/PDF631, e סוף II, junco, II p.967/PDF284, que as notas antigas diziam não ter encontrado. As referências foram corrigidas.
- Permanecem [?] nossos pastores, Tura, braço, nordeste, Kaftukh, poços, fortaleceu-se, Chelbon, mão/mãos, múltiplos, broquel e sua regência. Recusada a volta automática a recompensa em אספרך.
- Apoio PDF68,70,72,74 confrontado depois do aramaico; exposição prévia a XXI,1-3 declarada. Nenhuma letra recebida retificada; cancelamento e inserções elevadas preservados.'''.replace('a negativa não fica fora dos colchetes','a negativa não fica entre colchetes'),
glossario='''- באש עלי, XXI,7: foi mau para mim, sem dúvida lexical; I p.135/PDF151, ser mau/desagradar. שמאל: esquerda em XXI,8 e XXII,10, sem obrigar norte; II p.1591/PDF908, aberto nesta revisão.
- סוף II, XXI,18: junco; Yam Suf conserva mar de juncos, II p.967/PDF284. Não confundir com סוף fim/cessar nem identificar mar atual por essa glosa.
- אלון, XXI,19: carvalho, I p.67/PDF83. חלתא, XXII,4: vale, I p.457/PDF473, forma sem yod documentada. ערטל/ערטלי, XXII,33: nu, II p.1116/PDF433; a palavra portuguesa preserva o alcance figurativo.
- כהן/כהנא, XXII,15: sacerdote, I p.615/PDF631, corrigindo a antiga referência a כומר. Nenhuma forma preservada nova foi decidida.
- שגיו e ישגון, XXII,29 e 32: cresceram/crescerão, plural ativo, com diferença de tempo; comparação de כפלין continua [?], I p.659-660/PDF675-676.
- רעותנא, XXI,5: nossos pastores [?], com famílias de pastoreio e vontade comparadas em II p.1486-1487/PDF803-804; não converter automaticamente em vontade de II,23. אספרך, broquel [?], continua sem entrada exata demonstrada nas páginas consultadas.''',
coerencia='''A comparação por raiz conserva mistério para רז e não conta cedro ארז como ocorrência desse lema. קושט permanece verdade; נצב distingue planta e plantar; חסד não foi introduzido no lugar de outras palavras de bondade. חוי em XXII,3 admite informou-lhe na exposição de fato ao interlocutor, distinto de revelar mistério ou mostrar interpretação, com sentido comunicativo em nota. חזה continua ver/visão, sem fusão das famílias.

רוח é vento no sonho, espírito na aflição e lado/direção em XXII,8, conforme II p.1458/PDF775; não é variação gratuita. רעותנא não foi resolvido só por semelhança com רעותה. עין não foi confundido entre olhos e fonte. Nomes e identificações geográficas permanecem propostas anteriores; nenhum novo nome de lugar atual foi escolhido.''',
proximo='apêndice 1Q20, correção complementar de X,16 e encerramento da revisão integral')

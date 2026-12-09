from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote
from documentacao import documentar

documentar(Lote(["V","VI","VII"]),
resumo="""- V,8: fiel/confiável fechou com o próprio מהימן em Jastrow I p.347/PDF363, além da família de p.77-78/PDF93-94. V,13: fogo fechou com נור/נורא em II p.890/PDF207. VI,7: filha dele fechou com ברת/ברתא, I p.198/PDF214; a identidade do pai não foi recuperada.
- V,21: neste mistério repõe ב; VI,6: fortaleci-me em repõe ב antes da lacuna; VII,2: e as estrelas repõe ו. VI,2: [na] torna visível a preposição suprida na hipótese adverbial, sem eliminar a alternativa transitiva ainda discutida.
- VI,11: fui mostrado passou a foi-me mostrado, distinguindo receber uma demonstração de ser exibido; dois predicados preservados, com [?] abrangendo a análise de voz do par. A forma rara não foi declarada resolvida pelos verbetes de חוי, I p.432/PDF448, e ידע, I p.565/PDF581.
- VI,4: nova marca em visão [?], porque I p.443/PDF459 não documenta diretamente חזין; manto tem verbete em II p.815/PDF132, mas a ligação do trecho continua marcada.
- VI,19: incluídas nos dados e no original.txt de trabalho as palavras elevadas עד די e a qof isolada, já descritas na nota antiga e visíveis em p.32/PDF57. Até que já estava no português. Os quatro passos F37 estão em retificacoes.json; o PDF recebido não mudou. שפי admite também verter lentamente, além de ficar tranquilo, e קוה admite esperar/reunir, II p.1615,1326/PDF932,643: as alternativas contextuais continuam abertas.
- VII,5: a referência de retribuir foi ampliada até II p.1586/PDF903, onde está a acepção aramaica de compensar/pagar. VII,7: a análise antiga ouvir foi substituída pela análise de ואציחת com chet, já correta nos dados e no português; II p.1266/PDF583. Isso não é nova troca de transcrição.
- אוחת, VI,3, e a regência de לאנפוהי נסבא בי, V,12, não fecharam. As tentativas novas de sentido ficaram recusadas, com a proposta antiga ainda [?]. A sequência inicial …דא de VII,2 não foi convertida em demonstrativo seguro.""",
glossario="""- מהימן, V,8: fiel/confiável, dúvida lexical fechada. Jastrow I p.347/PDF363 documenta a própria forma; a referência geral a אמן não bastava para afirmar ausência do lema.
- נור, V,13: fogo, dúvida lexical fechada; II p.890/PDF207. A imagem permanece literal e a continuação perdida não foi completada.
- ברתה, VI,7: filha dele, dúvida lexical fechada; I p.198/PDF214. O pai continua sem antecedente conservado.
- חוי: revelar no discurso de mistério; em VI,11 a hipótese de recepção de uma demonstração visual passa a foi-me mostrado, com a voz do par de verbos ainda [?]. I p.432/PDF448; ידע em I p.565/PDF581. A diferença contextual não foi tomada como licença para trocar a voz de VI,16 por memória do inglês.
- ברזא, V,21: neste mistério, com ב preservado, como em mistério de V,20. O objeto do imperativo continua em aberto.
- שלם, VII,5: retribuir; acepção aramaica específica em II p.1586/PDF903, corrigindo a referência que acabava em p.1585.
- שפי e קוה, VI,19: tranquilo [?] e esperei continuam propostas, com verter e reunir como alternativas lexicais; II p.1615,1326/PDF932,643. חזין, VI,4, recebeu marcador, sem substituir a forma da fonte por חזיון.""",
coerencia="""Foram cruzadas as famílias חוי, רז, נצב, דבר, שלם e צוח com as ocorrências já lidas e os candidatos do livro. O ב de ברזא segue o de ברז em V,20; mistério continua a escolha de I,2-3 e VI,12. נציבת, fui plantado, VI,1, é verbo passivo, distinto do nome planta de I,1/II,15 e do verbo plantei em XII,13. Mostrar em VI,11 foi explicado pelo contexto visual e pela construção passiva ainda duvidosa; revelar continua nos discursos de mistério. שלם em VI,9-10 tem completar-se e em VII,5 retribuir, diferença de sentido e tema registrada, não deriva a corrigir mecanicamente. As formas dos nomes, o título proposto de V,29 e a metáfora do cadinho permanecem sem aprovação de Walber. Casos das colunas seguintes serão reabertos no respectivo lote, sem importar soluções por parentesco de letras.""",
licao="""Procure também a forma de dicionário e suas remissões, além da raiz provável
Em V,8 de 1QapGen, a primeira consulta só tinha a família אמן, I p.77-78/PDF93-94, e deixava fiel [?]. A forma מהימן está em I p.347/PDF363, sob a família הימן, com o sentido fiel/confiável; a imagem foi aberta e a marca lexical fechou. Condição de uso: depois da busca pela raiz sem afixos, pesquisar também a forma recebida e os lemas alternativos/remissões do dicionário, sobretudo em verbos fracos ou formas causativas lexicalizadas. Limite: encontrar a entrada fecha o léxico neste contexto, sem recuperar o referente da frase cortada nem resolver construções de outras passagens.""",
proximo="X-XIV")

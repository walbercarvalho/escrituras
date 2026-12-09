"""Documenta o lote depois da conferência das entregas. Só acrescenta a esta revisão."""
from pathlib import Path
import collections
import json
import re

H=Path(__file__).resolve().parent
W=H.parents[1]
B=W.parent
R=next(p for p in H.parents if (p/"CATALOGO.md").is_file())
REL="05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/RELATORIO.md"
def ler(p):return json.loads(p.read_text(encoding="utf-8"))
def grava(p,t):
    assert "\u2014" not in t,"Travessão longo no texto novo"
    p.write_text(t,encoding="utf-8",newline="\n")
def acrescenta(p,t):
    atual=p.read_text(encoding="utf-8")
    assert t.splitlines()[0] not in atual,"Entrada já registrada"
    assert "\u2014" not in t
    p.write_text(atual.rstrip()+"\n\n"+t.rstrip()+"\n",encoding="utf-8",newline="\n")

def main():
    v=ler(H/"verificacao.json");assert v["falhas"]==0
    propostas=ler(H/"aceitas.json");aplicadas=ler(H/"aplicadas.json")
    assert len(propostas)==49 and len(aplicadas)==45
    tipos=collections.Counter(p["tipo"] for p in aplicadas)
    d={c:ler(W/f"1qapgen-coluna-{c}-dados.json") for c in ("I","II")}
    pend={c:ler(W/f"1qapgen-coluna-{c}-revisao-pendente.json") for c in ("I","II")}
    dec=R/"DECISOES.md";t=dec.read_text(encoding="utf-8")
    f=max(map(int,re.findall(r"^F(\d+)\.",t,re.M)))+1
    acrescenta(dec,f"F{f}. Revisão do Gênesis Apócrifo pelo Codex, pedido de Walber em 09/12/2026. Escopo: 17 colunas e apêndice 1Q20, com as frentes A (releitura), B (coerência por raiz), C (dúvidas) e lista de pontos onomásticos, pelo método da tarefa anexada. Ordem: I-II; V-VII; X-XIV; XV-XVII; XIX-XX; XXI-XXII; apêndice. Parada expressa depois de I-II para mostrar o relatório antes de continuar. Depois do aval desse primeiro lote, seguir os demais sem nova parada, com relato de cada lote. A revisão não autoriza decidir nomes pendentes nem substituir leituras inseguras: propostas primeiro, segunda conferência e só então aplicação com correspondência única. O pedido posterior para continuar de onde parou dá andamento ao lote em curso; ainda não houve avaliação do relatório de I-II. Nenhuma aprovação filológica foi atribuída a essa continuidade.")

    coerencia="""# Coerência por raiz, revisão de I-II

Data: 09/12/2026. O arquivo concordancia-raizes.json conserva o retrato anterior às trocas, para permitir conferir o diagnóstico.

Foram buscadas 18 famílias ou grupos consonantais: נצב, שלה, רז, רשע, קצת, נחת, עבד, חלץ, נדן, ענת, אנס, רוח, רהט/רט, רעות, דחל, חוי, שני, מלל. As buscas incluem formas flexionadas e variantes curtas selecionadas na leitura. São listas de candidatos, não uma identificação automática de raízes.

- נצבתא, I,1, e נצבת, II,15: planta nos dois lugares. נצבת em XII,13 é verbo, plantei; não se troca um verbo por um nome. נצבת de XIV,13 ainda está plantação e precisa de exame no lote X-XIV, antes de uniformizar seu sentido.
- שני/שנא: se alterar em II,2.11.12.17. O perfeito e o particípio continuam distintos, sem converter todo o discurso a um tempo só.
- רטת/רט: corri e correu são flexões da mesma proposta de família breve, ainda [?] nos dois lugares. רט dentro de Hurarat e ערטלי, nu, são falsos candidatos.
- רז: mistério em I,2-3 e nas ocorrências de V-VI. ארז, cedro, contém as mesmas duas letras finais, mas é outra palavra e não entra nessa uniformização.
- רשע: perversidade, sem trocar o nome Birsha, que contém a sequência dentro de um nome próprio.
- קצת: I,10 admite fim/parte sem complemento. XIV,16-17 tem de parte dos ramos; esse complemento permite o sentido partitivo. Não se impõe parte a I,10 por contagem de ocorrências.
- נחת: descer em I,27 continua incerto. XII,8, desci, e XX,12, lágrimas desciam, têm construções próprias; pousar da arca em X,12 não se resolve só por parentesco de letras.
- עבד: fazer em I,28-29, com trabalho, passagem de tempo e nomes de servo distinguidos em seus contextos posteriores. A forma sem vogais de I,29 não decide entre perfeito e particípio.
- רוח: preservada ruach para estado interior e certos usos de espírito/vento; ruche, ventos de, e lados em XXII,8 já têm diferenças de sentido registradas no glossário. Não se fundiram essas acepções.
- חוי: revelar em II e V-VI. Ficam para os lotes correspondentes os casos fui mostrado de VI,11 e [e mostrei] [a ela a interpretação] de XIX,19: examinar o tema e o contexto antes de concluir que há deriva.
- רעותה, II,23, vontade, não é o mesmo nome que רעותנא, nossos pastores, XXI,5. O encontro de letras não autoriza uniformização.
- מלל, falar, e דחל, temer, mantêm a família portuguesa com as flexões do contexto. Os grupos חלץ, נדן, ענת e אנס não mostraram outro emprego comparável no conjunto pesquisado; suas dificuldades são locais e continuam nas notas.

As formas das outras colunas serviram ao diagnóstico de coerência, sem revisão integral dessas colunas nem alteração de seus dados. Os achados precisam voltar ao impresso quando o lote correspondente for examinado.
"""
    grava(H/"coerencia.md",coerencia)

    # Substitui apenas a seção corrente de I-II; as demais seções são preservadas.
    p=R/"REVISAO-PENDENTE.md";t=p.read_text(encoding="utf-8")
    inicio=t.index("## Gênesis Apócrifo, 1QapGen ar, I-II")
    fim=t.index("\n## ",inicio+4)
    nova="""## Gênesis Apócrifo, 1QapGen ar, I-II: revisão de 09/12/2026

Estado atual: 18 marcas em 15 registros, sendo I seis em cinco e II doze em dez. Antes: 18 em 14 registros. Fecharam duas dúvidas lexicais: I,1, planta, e o primeiro marcador de II,23, sua vontade. Foram acrescentadas duas: II,20, se quisesse, e II,22, correu. As dezesseis marcas antigas restantes permanecem abertas; quatorze têm notas reformuladas e duas, I,10 e II,4, mantêm a nota anterior após a consulta. Isso não valida as passagens nem aprova os nomes.

Original e proposta antiga das dúvidas fechadas: [fechadas.json](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/fechadas.json). Todas as marcas antigas e as novas: [auditoria das dúvidas](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/auditoria-duvidas.json). Os identificadores históricos de Arqabat e Parwayin foram preservados; seu número final não foi reaproveitado quando o primeiro marcador da linha fechou. O campo ocorrência informa a posição atual.

| ID | Passagem atual | Notas | Entrega |
|---|---|---|---|
"""
    for c,ps in pend.items():
        for item in ps:
            nova+=f"| {item['id']} | {c},{item['linha']}, marcador {item['ocorrencia']} | {', '.join(item['notas'])} | [texto e notas](05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-coluna-{c}.md) |\n"
    t=t[:inicio]+nova+"\n"+t[fim:]
    p.write_text(t,encoding="utf-8",newline="\n")
    acrescenta(p,f"## 1QapGen: resumo da revisão parcial de 09/12/2026\n\nI-II revistas, demais lotes aguardam o aval previsto na F{f}. No conjunto de 17 colunas e apêndice: 128 marcas em 103 registros, antes 128 em 102. As demais seções datadas acima registram os lotes do rascunho original; os totais parciais que elas citam são históricos. [Relatório atual]({REL}).")

    acrescenta(R/"GLOSSARIO.md","""## 1QapGen: revisão de 09/12/2026

Revisão parcial, I-II. Não é aprovação onomástica nem decisão editorial nova de Walber.

| Original/família | Escolha corrente e alcance | Evidência aberta nesta revisão | Limite |
|---|---|---|---|
| נצבתא / נצבת | planta em I,1 e II,15; substitui plantação nesses dois lugares | Jastrow II p.927/PDF244, planta/rebento; impresso p.28/PDF53 | referente de I,1 perdido; XII,13 é verbo, plantei; XIV,13 fica para o lote próprio |
| שני / שנא | alterar-se em II,2.11.12.17, com a flexão do contexto | Jastrow II p.1606/PDF923; impresso p.28,30/PDF53,55 | o perfeito não foi confundido com o particípio |
| רטת / רט | corri [?], II,19; correu [?], II,22 | Jastrow II p.1454/PDF771, família רהט; impresso p.30/PDF55 | o verbete não comprova diretamente as duas grafias curtas; marca nova em II,22 |
| ענתא | hora [?], II,10; relação/dever conjugal em nota como alternativa | Jastrow II p.1097/PDF414 | corrige a referência antiga a p.1067/PDF384; a ambiguidade contextual continua |
| רעותה | sua vontade, II,23, sem marcador lexical | Jastrow II p.1486/PDF803, רעותא; impresso p.30/PDF55 | a ligação perdida não foi recuperada; não confundir com pastores de XXI,5 |
| ביצבא | se quisesse [?], II,20 | Jastrow II p.1258/PDF575, צבא/צבי; I p.588-589/PDF604-605, יצב/יציב | nova dúvida: a condicional não está demonstrada; certamente também não foi aplicado por aproximação |

Pontos para Walber, sem decisão neste lote: categoria de Arqabat e identidade/vocalização de Parwayin; demais nomes e títulos continuam com as propostas anteriores. Jastrow I p.121/PDF137 documenta ארכבתא, camada superior, mas suas consoantes não são ארקבת; essa aproximação não autoriza mudar o original nem o nome. As escolhas de נחת e עבד em I,27.29, de descanso/segurança em I,26 e de ruach em II,13 permanecem provisórias. Relatório e busca por raiz em 05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/.
""")

    acrescenta(R/"PROGRESSO.md",f"""## Gênesis Apócrifo: revisão parcial de I-II, 09/12/2026

- Concluído neste lote: 39 registros editoriais relidos, 36 com palavras e três intervalos/vestígios sem palavra traduzível; 34 notas conferidas; 40 conjunções cotejadas. Foram registradas 49 propostas, aceitas 45 e recusadas quatro: sete trocas no português, vinte nas notas e dezoito nas análises. Não houve nova retificação da transcrição.
- Dúvidas do lote: 18 em 14 registros antes; 18 em 15 agora. Duas lexicais fechadas, duas marcas novas; dezesseis antigas mantidas. No livro com apêndice: 128 em 103 registros. Nomes continuam pendentes.
- Entregas: Markdown I-II, análises, consultas, conferências e pendências sincronizados; HTML de estudo e leitura fluida gerados novamente; estante regenerada. Tabela de nomes conferida, sem nova forma a alterar. Verificação: 350 registros e 207 notas correspondentes, zero falhas estruturais; integridade das três fontes preservada.
- [Relatório]({REL}). Pendente: aval de Walber depois de ler este primeiro lote (F{f}); só então V-VII e os lotes seguintes. Nenhuma aprovação filológica ou conclusão da revisão integral foi declarada.
""")

    lic=R/"LICOES.md";t=lic.read_text(encoding="utf-8")
    nums=list(map(int,re.findall(r"^#{1,4} L(\d+)",t,re.M)));l=max(nums)+1
    acrescenta(lic,f"""### L{l:03}: Depois de corrigir a tradução, conferir se a análise ainda descreve a leitura antiga

Data: 09/12/2026. A revisão independente de 1QapGen I-II encontrou a correção nominal de II,1 já na nota, mas a análise ainda chamava concepção/gravidez de verbos. A transcrição e o português já tinham רטת em II,19; a análise continuava atribuindo tremor a II,17. Havia também deslocamento de על em II,9 e do vacat de II,11. Foram corrigidos dezoito campos de análise, sem nova troca das letras recebidas. Evidência: [relatório]({REL}), propostas e aplicadas.json; impresso p.28,30/PDF53,55. Condição de uso: ao revisar uma unidade retificada, confrontar dados, análise corrente, notas e cópias de leitura; preservar o registro inicial como histórico, mas identificar claramente qual análise vale agora. Limite: sincronizar arquivos não demonstra a interpretação; I,26, II,13 e II,20 continuam marcados, e o dicionário não resolve a sintaxe perdida. É uma lição da revisão parcial; o balanço final do livro só será atualizado como concluído depois de todos os lotes.
""")

    acrescenta(R/"DIARIO.md",f"""## 09/12/2026: revisão independente de 1QapGen, primeiro lote I-II

- Pedido recebido no anexo de Walber: revisar o rascunho completo, começando por I-II e parando para avaliação. Escopo registrado na F{f}; não foi retomada a tradução de Jubileus nesta tarefa.
- Leituras preparatórias: AGENTS, catálogo, decisões pertinentes, glossário aramaico e seções do livro, progresso, diário recente, lições, pendências, preparação, balanço e relatórios-modelo da revisão de Jubileus. Os dados das duas colunas e seus arquivos de trabalho foram lidos antes das trocas.
- Frente A: duas passagens pelas imagens aramaicas da Study Edition p.28,30/PDF53,55; 39 registros, 36 com palavras e três sem palavra traduzível, preservando os intervalos. Conferidas 40 conjunções, preposições e repetições, sufixos, formas verbais, suplementos e restaurações. Identificadas análises antigas que contradiziam correções já feitas; sincronizados dezoito campos. Não se corrigiu de novo a transcrição nem se alterou uma fonte recebida.
- Frente C: dezoito marcas antigas reabertas com as imagens e os verbetes registrados em auditoria-duvidas.json. Fecharam I,1, planta, e a dúvida lexical de vontade em II,23; novas marcas em II,20 e II,22. Corrigida a referência de ענתא para Jastrow II p.1097/PDF414, depois de conferir a antiga p.1067/PDF384. As dúvidas contextuais permaneceram; as imagens dos verbetes e seus limites estão relacionados nos arquivos de consultas e no relatório.
- Frente B: busca de dezoito famílias consonantais em todas as colunas, com exame dos falsos candidatos. Planta e alterar uniformizados dentro do lote; a mesma limitação de רטת foi marcada em רט. Achados das demais colunas ficaram para seus lotes. Nomes não decididos.
- Propostas: 49, escritas antes da aplicação. A mesma sessão fez a segunda conferência como pede o anexo; nenhum segundo agente foi usado. Aceitas 45, recusadas quatro. Sete trocas no português, vinte nas notas e dezoito nas análises. Hipóteses de baixa confiança ficaram registradas sem aplicação. O script recusou uma troca inexistente antes de gravar e conferiu todos os trechos exatos dos dois arquivos antes de escrever.
- Apoio posterior: somente I-II em p.29,31/PDF54,56; divergências permaneceram nas notas, sem importação automática de interpretação inglesa.
- Entregas: Markdown I-II e seus arquivos de trabalho, propostas, decisões da segunda conferência, aplicação, auditorias, coerência, pendências e relatório. HTML de estudo e leitura fluida gerados de novo; estante regenerada; tabela de nomes conferida e conservada. Os arquivos das outras colunas permaneceram iguais ao histórico.
- Conferência das entregas: 350 registros, 207 notas e 128 marcas em 103 registros no livro com apêndice; zero falhas no script. As três fontes conservaram os hashes do recebimento. Não houve inspeção visual do HTML nem teste de celular, e a conferência estrutural não é validação filológica.
- Documentação: GLOSSARIO, REVISAO-PENDENTE, PROGRESSO, DECISOES e este diário atualizados; lição L{l:03}. [Relatório]({REL}). Pendente: mostrar o lote a Walber e aguardar seu aval antes de V-VII. O balanço do livro de 07/12 é histórico; a revisão integral ainda não terminou.
""")

    # Aviso de estado atual no balanço histórico, sem encerramento falso da revisão integral.
    p=B/"balanco.md";t=p.read_text(encoding="utf-8")
    aviso="**Atualização de 09/12/2026:** I-II passaram pela primeira revisão; os demais lotes ainda aguardam revisão. Há agora 128 marcas em 103 registros no conjunto, mantendo 350 registros e 207 notas. Os números abaixo descrevem o encerramento do rascunho em 07/12. [Relatório parcial](_trabalho/revisao/lote-I-II/RELATORIO.md). Aprovação de Walber pendente."
    assert aviso not in t
    partes=t.split("\n",1);p.write_text(partes[0]+"\n\n"+aviso+"\n"+partes[1],encoding="utf-8",newline="\n")

    tipo_tabela="\n".join(f"| {tipo} | {n} |" for tipo,n in tipos.items())
    rel=f"""# Revisão do Gênesis Apócrifo, lote I-II

Data: 09/12/2026. Estado: rascunho parcialmente revisto; aprovação de Walber pendente. Parada expressa depois deste lote, F{f}. As demais colunas e o apêndice ainda não passaram por esta revisão.

## Como foi feito

1. Leitura independente do rascunho conforme a tarefa recebida: duas colunas contra as imagens da Study Edition p.28,30/PDF53,55. Foi aplicada a lista de palavras pequenas, preposições, sufixos, formas verbais, análise e colchetes. Não houve nova retificação de transcrição. [Auditoria dos 39 registros](auditoria-linhas.md), com original, português e análise no JSON correspondente.
2. Cada uma das dezoito marcas antigas foi reaberta com a imagem e o Jastrow. O registro distingue fechar o léxico de recuperar uma oração perdida. [Auditoria das dúvidas](auditoria-duvidas.json) inclui também as duas marcas novas. Consultas por unidade nos arquivos -consultas.md; nenhuma busca OCR foi tratada como leitura de um verbete.
3. Frente B: busca de dezoito famílias consonantais nas 17 colunas e no apêndice; candidatos filtrados pelo contexto, inclusive homógrafos e pedaços de nomes. [Coerência e limites](coerencia.md). Só os dados de I-II foram alterados.
4. [Propostas](propostas.json) escritas antes das trocas: 44 inicialmente e cinco complementares durante a sincronização final. A mesma sessão fez a segunda conferência nas imagens, como pede o anexo; não foi usado outro agente nem se alega uma terceira auditoria independente. [Aceitas e recusadas](aceitas.json) registram um motivo por proposta. Quatro hipóteses de baixa confiança ficaram sem aplicação.
5. [Aplicação](aplicadas.json) por correspondência única do trecho antigo. Todos os trechos foram conferidos em memória antes de gravar os dois arquivos; uma troca inexistente foi recusada no ensaio de falha sem gravação. As cinco correções complementares passaram pelo mesmo exame.
6. Depois da leitura aramaica e das propostas, conferido o apoio apenas nos trechos I-II de p.29,31/PDF54,56. Não se converteram as soluções inglesas em texto-base nem se copiaram suas notas.
7. Markdown, HTML de estudo e leitor gerados de novo; estante regenerada e tabela de nomes conferida, sem forma nova a mudar. [Verificação](verificacao.json): 350 registros, 207 notas, zero falhas estruturais. Os 45 registros de troca reconstituem exatamente os dois dados atuais a partir do histórico. [Integridade das fontes](integridade-fontes.json): três hashes preservados.

## Números

| Medida | Resultado |
|---|---:|
| Registros editoriais relidos | 39 |
| Com palavras / sem palavra traduzível | 36 / 3 |
| Notas do lote | 34 |
| Conjunções ו conferidas com e | 40 |
| Propostas / aplicadas / recusadas | 49 / 45 / 4 |
| Trocas no português / notas / análise | 7 / 20 / 18 |
| Registros com português modificado | 7 |
| Novas retificações de transcrição | 0 |
| Marcas antes / depois | 18 / 18 |
| Registros com marcas antes / depois | 14 / 15 |
| Dúvidas lexicais fechadas / marcas novas | 2 / 2 |

I ficou com seis marcas em cinco registros; II, doze em dez. Das dezoito marcas anteriores, duas fecharam e dezesseis permaneceram; quatorze das mantidas tiveram suas notas reformuladas. I,10 e II,4 conservaram a nota anterior após nova consulta. No livro com o apêndice: 128 marcas em 103 registros, antes 128 em 102. Intervalo de lacuna é um registro editorial, sem pretensão de ser uma linha inteira recuperada.

Tipos das trocas aplicadas, contando campos alterados e não dúvidas independentes:

| Tipo | Trocas |
|---|---:|
{tipo_tabela}

## Correções e dúvidas relevantes

- I,1 e II,15: planta substitui plantação. Jastrow II p.927/PDF244 documenta planta/rebento; a dúvida lexical de I,1 fecha, sem identificação de seu referente perdido.
- II,14: Eu te juro repõe o pronome אנה expresso. A classificação do tema de יאמיא continua em aberto.
- II,17: se alterou acompanha a família de II,2.11.12. A análise deixou de atribuir a essa linha o רטת de II,19; as letras da transcrição já estavam corretas antes desta revisão.
- II,20: acrescentado [?] a se quisesse. A hipótese da família צבא/צבי não demonstra uma condição; a alternativa de certeza pela família יצב/יציב também não foi aplicada sem prova da formação.
- II,22: acrescentado [?] a correu, pela mesma limitação da forma breve em corri [?], II,19. Isso impede que a mesma identificação apareça certa num lugar e incerta no outro.
- II,23: sua vontade perdeu a marca lexical, com רעותא em Jastrow II p.1486/PDF803; a ligação perdida permanece lacuna. Arqabat e Parwayin continuam [?], sem decisão onomástica.
- II,10: referência de ענתא corrigida de p.1067/PDF384 para p.1097/PDF414. O verbete oferece tempo e dever conjugal; a ambiguidade hora/relação e a imagem da bainha continuam abertas.
- Análises: corrigidos, entre outros, o nominal de II,1, a posição de על em II,9, o vacat depois de II,11, a análise atual de אנסת em II,13, a corrida de II,19 e o particípio de II,21. A análise inicial foi preservada como histórico, seguida da seção corrente datada.

## Propostas recusadas

- I,26, [haverá] por [há]: o futuro do suplemento não é demonstrado por הוא, mas a oração perdida também não permite declarar fechada outra ligação. O problema ficou explícito em N8 e permanece [?].
- I,27, retirar [?] de descer a ela: a família lexical provável não basta para fechar a formação e o contexto.
- II,19, retirar [?] de corri: רהט documenta correr, sem comprovar diretamente רטת.
- II,25, digo-te por direi a ti: o presente performativo pode representar o ato da fala; não foi demonstrado um futuro inequívoco. A divergência da análise inicial é explicada em N19.

## Pontos para Walber e continuidade

As formas e categorias de Arqabat e Parwayin, os nomes e as vocalizações já propostos continuam sem aprovação. Não se pede uma decisão onomástica coletiva neste relatório. A consulta de ארכבתא, camada superior, Jastrow I p.121/PDF137, não autoriza substituir ארקבת: as consoantes diferem.

Para os próximos lotes: examinar נצבת em XIV,13; os temas de חוי em VI,11 e XIX,19; continuar a conferência das formas breves sem trocar letras por semelhança. O próximo lote é V-VII, apenas depois do aval ao primeiro relatório; a seguir valem os lotes e a continuidade já definidos na tarefa.

## Limites

- A revisão não é aprovação filológica. As dezoito marcas atuais e as propostas de nomes continuam pendentes.
- Nem todos os verbetes históricos sem relação com os achados ou os marcadores foram reabertos, particularmente as buscas onomásticas. As notas distinguem consultas atuais das históricas. As páginas usadas como evidência nova foram efetivamente abertas em imagem; não se alegou consulta só por busca OCR.
- Não foi feita colação com outro testemunho aramaico nem leitura direta das publicações citadas na bibliografia da Study Edition. Esta edição não traz aqui aparato de cada palavra que permita encerrar as formações raras; não se inventou esse aparato.
- A busca por raiz é uma lista de candidatos e inclui falsos encontros; não substitui a releitura das outras colunas. Seus dados ficaram preservados.
- Não houve inspeção visual do HTML nem teste de celular. A conferência das entregas demonstra correspondência dos arquivos, não validade da interpretação.
- Lição reaproveitável L{l:03}; balanço final da revisão integral ainda pendente. A tabela do balanço de 07/12 continua como retrato histórico, agora com aviso do estado parcial.

## Leitura e documentação

- [Leitor em português](../../1qapgen-leitura-fluida.html), com o livro inteiro e apenas I-II revistas nesta tarefa.
- [Estudo com aramaico e notas](../../1qapgen-leitura.html).
- [Coluna I](../../1qapgen-coluna-I.md) e [coluna II](../../1qapgen-coluna-II.md).
- DECISOES, GLOSSARIO, REVISAO-PENDENTE, PROGRESSO, DIARIO e LICOES atualizados. Originais e propostas antigas das dúvidas fechadas preservados em [fechadas.json](fechadas.json).
"""
    # Os HTML ficam três níveis acima de lote-I-II: revisão, trabalho, livro.
    rel=rel.replace("](../../", "](../../../")
    grava(H/"RELATORIO.md",rel)
    (H/"registro-documentacao.json").write_text(json.dumps(dict(decisao=f"F{f}",licao=f"L{l:03}",relatorio=REL),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Documentação e relatório gravados; F{f}; L{l:03}")

if __name__=="__main__":main()

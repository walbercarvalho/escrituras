"""Segunda passagem editorial: sincronização restante das análises, sem nova leitura portuguesa."""
from pathlib import Path
import copy
import json

H=Path(__file__).resolve().parent
W=H.parents[1]
data={c:json.loads((W/f"1qapgen-coluna-{c}-dados.json").read_text(encoding="utf-8")) for c in ("I","II")}
novas=[]
itens=[
 ("I","1","linhas.1.analise","ועם, ו e preposição עם, e com; נצבתא, nome feminino enfático da família נצב, planta/rebento, Jastrow II p.927/PDF244. Planta é a escolha lexical corrente, também em II,15. A relação e o referente foram perdidos; não identificar uma personagem nem reconstruir a oração.","PDF53 confirma o nome e a preposição; PDF244 documenta planta/rebento. A análise deve acompanhar o termo já corrigido."),
 ("I","1-29","notas.N13.texto",None,"A nota é uma comparação histórica de 06/12; a data explícita evita que sua declaração sobre o apoio seja tomada como relato da revisão atual."),
 ("II","11","linhas.11.analise","[…] שגי, muito; לבי, coração com sufixo de primeira pessoa; עלי, literalmente sobre mim, em mim idiomaticamente; אדין, então; אשתני, שני, perfeito reflexivo de terceira pessoa masculina singular, se alterou, distinto do particípio de II,2. O vacat está depois da reação em II,11 e antes de וכדי חזת em II,12, não entre II,10 e II,11. A lacuna não fixa sozinha os limites da citação.","PDF53 coloca vacat depois de אשתני e antes do número 12; a análise antiga o deslocava. A distribuição dos dados não muda."),
 ("II","13","linhas.13.analise","באדין, então; אנסת, אנס, perfeito Peal de terceira pessoa feminina singular, conteve/forçou; não se mantém como análise fechada a antiga hipótese retomou/fortaleceu. רוחהא, רוח com sufixo feminino de terceira pessoa, sua ruach, estado interior ainda [?], N9. ועמי, e comigo; תמלל, מלל, imperfeito Pael de terceira pessoa feminina singular no contexto, fala; ולי, e a mim; תאמר, אמר, imperfeito Peal de terceira pessoa feminina singular, diz. יא מרי ויא אחי, ó meu senhor e ó meu irmão; [דכרלך] é restauração editorial do imperativo. Jastrow I p.86/PDF102 e II p.1458/PDF775, reabertos em imagem.","PDF53 confirma os verbos e sufixos; PDF102 inclui conter e PDF775 os sentidos de ruach. A análise inicial não tinha acompanhado a nota corrigida."),
 ("II","15","linhas.15.analise","די introduz o conteúdo do juramento. מנך é מן com sufixo de segunda pessoa masculina singular, de ti; repete-se três vezes, com dois ו preservados. זרעא e הריונא são nomes enfáticos, esta semente e esta gravidez; נצבת é nome em construção, planta de, com פריא, fruto, e דן restaurado. A mesma família nominal de I,1 recebe planta, Jastrow II p.927/PDF244. Os três [é] suprem ligação nominal; [deste] marca o demonstrativo restaurado. Não fundir os três membros.","PDF53 confirma a tríplice expressão e a restauração; PDF244 documenta a família nominal. A análise agora acompanha planta em ambos os lugares."),
]
for c,n,campo,novo,motivo in itens:
 grupo,chave,atributo=campo.split(".");r=next(r for r in data[c][grupo] if str(r["numero" if grupo=="linhas" else "id"])==chave)
 antigo=r[atributo]
 if novo is None:novo="Registro histórico de 06/12/2026, anterior à revisão atual: "+antigo
 novas.append(dict(id=f"P{45+len(novas):02}",coluna=c,unidade=f"{c},{n}",frente="A",tipo="análise corrigida" if grupo=="linhas" else "nota",campo=campo,antigo=antigo,novo=novo,motivo=motivo,evidencia=f"Study Edition p.28/PDF53, {c},{n}; páginas do Jastrow indicadas no texto quando pertinentes",confianca="alta",estado="aguarda segunda conferência"))
p=H/"propostas.json";orig=json.loads(p.read_text(encoding="utf-8"));p.write_text(json.dumps(orig+novas,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("5 propostas adicionais registradas; nenhuma alteração aplicada")

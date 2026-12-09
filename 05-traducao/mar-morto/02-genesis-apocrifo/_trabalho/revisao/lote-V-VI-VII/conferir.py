from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rotina import Lote,read,sincronizar,verificar

L=Lote(["V","VI","VII"])
casos={
"V,1":"PDF55 tem וכתב, sem prefixo de imperfeito; a homografia nominal/verbal continua marcada, com p.679/PDF695.",
"V,5":"PDF55 mostra ומדמא לא הווא; a análise corrente passa a seguir a perífrase já corrigida no texto, com דמא em p.313/PDF329.",
"V,8":"PDF55 conserva מהימן. A própria forma, fiel/confiável, está em p.347/PDF363; fecha-se só o léxico, sem restaurar seu referente.",
"V,12":"PDF55 conserva ל antes de אנפוהי e בי no fim do grupo. P.915/PDF232 oferece a família נסב, sem fechar a regência; a nota mantém a reserva.",
"V,13":"PDF55 mostra נור completo e a oração seguinte cortada. P.890/PDF207 registra o aramaico fogo, sem exigir completar a continuação.",
"V,17":"PDF55 conserva עלמא יהבין. A nota distingue o particípio plural do nome ambíguo, sem converter eternidade em certeza.",
"V,21":"PDF55 tem ברזא דנא: o ב pertence à expressão. Neste mistério o conserva como em mistério de V,20; o objeto do imperativo continua em aberto.",
"V,29":"PDF55 tem כתב מלי נוח e lacuna; p.679/PDF695 admite nome e verbo. Cabeçalho permanece hipótese, sem decisão do nome.",
"VI,1":"PDF55 confirma os dois לקושט e os predicados יעית, נפקת, נציבת. A análise de infância/destinação estava superada pelas próprias notas e pelos verbetes reabertos.",
"VI,2":"PDF55 tem וקושטא, sem ב. Os colchetes só tornam visível a preposição da hipótese já adotada; não impõem a alternativa transitiva ainda incerta.",
"VI,3":"PDF55 tem אוחת, não אורח. As buscas de família não demonstram se apressou; a nota e a análise não apresentam a hipótese como verbete localizado.",
"VI,4":"PDF55 conserva בחזין e במעיל. P.443/PDF459 não confirma a primeira forma como visão; p.815/PDF132 documenta manto, sem recuperar sua ligação. As duas dúvidas são distinguidas.",
"VI,6":"PDF55 mostra ב no final conservado de ואתקפת. Em repõe a preposição, sem preencher o complemento perdido.",
"VI,7":"PDF55 tem ברתה, sufixo de terceira pessoa, e três parcialmente restaurado. P.198/PDF214 registra filha; a identidade do pai não foi inventada.",
"VI,11":"PDF57 mostra ואחואת ואודעת. São dois predicados; a correção portuguesa evita dizer que Noach foi exibido e conserva a reserva sobre a voz de ambos.",
"VI,13":"PDF57 conserva dois עלי, o segundo com letra elevada. A análise antiga לי e a interpretação de vigília estavam superadas; os prefixos ב continuam como por.",
"VI,15":"PDF57 conserva [מ]שלחת, קדישא רבא e לך אמרין. A missão permanece incerta e o plural dizem não vira disse; não se decide uma pessoa enviada só pelo inglês.",
"VI,16":"PDF57 conserva וחוית e o contexto cortado. P.432/PDF448 não determina sozinho o tema qumrânico; revelei permanece com dúvida.",
"VI,17":"PDF57 tem יצלחון plural. P.1283/PDF600 traz passar/prosperar; a lacuna impede fechar alcance e sujeito.",
"VI,18":"PDF57 põe מסתם em 18 e a inserção עד די depois de וקוית em 19. A análise deixou de deslocar a inserção; duração e voz do particípio continuam abertas.",
"VI,19":"Recorte ampliado de PDF57 confirma עד די ק acima do final de וקוית em 19, não na linha 18. Ayin/dalet/qof comparadas na mesma página; tipografia, ausência de aparato por palavra, verbetes e localização registrados nos quatro passos. A fonte recebida não é alterada.",
"VII,2":"PDF57 tem וכוכביא ועיריא: dois e. A sequência …דא não tem começo conservado que autorize convertê-la com segurança num demonstrativo inteiro.",
"VII,5":"PDF57 conserva משלם com sujeito אנה; p.1586/PDF903 traz especificamente compensar/pagar no aramaico. A referência foi ampliada até a página correta.",
"VII,7":"PDF57 mostra ואציחת, com ח, já correto nos dados. A análise inicial omitia a letra e dava ouvir; passa a seguir a família צוח de p.1266/PDF583.",
}
razoes={}
for p in read(L.h/"propostas.json"):
    if p["confianca"]=="baixa":
        razoes[p["id"]]=("recusada","A segunda leitura não fecha a construção ou a delimitação: "+p["motivo"]+" Permanece como achado, sem troca.")
    else:razoes[p["id"]]=("aceita",casos[p["unidade"]])
L.aplicar(razoes)
sincronizar(L)
verificar(L)

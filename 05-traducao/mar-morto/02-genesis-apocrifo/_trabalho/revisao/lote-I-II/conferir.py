"""Registra a segunda leitura humana das propostas, sem tocar nos dados."""
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
propostas=json.loads((HERE/"propostas.json").read_text(encoding="utf-8"))
razoes={
 ("I","1"):"A segunda leitura de PDF53 confirma נצבתא. A entrada de PDF244 permite planta; não se completa o referente perdido.",
 ("I","26"):"PDF53 conserva ובמשלהן לכון שלה הוא. As notas passam a admitir expressamente que a segmentação e o futuro não foram demonstrados; não há mudança semântica automática.",
 ("I","27"):"PDF53 conserva למחת להא. Os dois verbetes reabertos não restituem a oração perdida; a nota mantém a reserva.",
 ("I","28"):"PDF53 mostra o fecho do colchete antes de עין e conserva למעבד אנשא לארעא. Corrigir a análise antiga não muda a transcrição dos dados.",
 ("I","29"):"PDF53 tem עבד sem vogais. Perfeito e particípio Peal não se distinguem só pelas consoantes; o texto continua com dúvida.",
 ("II","1"):"PDF53 conserva הריאתא / הריא. A nota já corrigia a análise verbal para nominal; sincronizar a análise corrente e preservar a dúvida do referente final.",
 ("II","2"):"PDF53 tem עלי e משתני; a nota explicita o literal sobre mim e o particípio, sem impor esse idiomatismo ao português.",
 ("II","8"):"PDF53 tem בחלץ תקיף. PDF489 não demonstra a acepção interior: mantém-se a hipótese e o marcador.",
 ("II","9"):"PDF53 põe על antes de עדינתי nesta mesma linha. A análise anterior que a levava a II,10 contradizia a imagem.",
 ("II","10"):"PDF53 confirma ענתא e נדנהא. PDF414 traz a entrada correta de ענתא; PDF196 confirma bainha, sem decidir a metáfora. As duas dúvidas ficam.",
 ("II","13"):"PDF53 tem אנסת e depois תמלל / תאמר com עמי / לי. Conter, fala/diz e os complementos são preservados; não se fecha a interpretação de ruach.",
 ("II","14"):"PDF53 mostra אנה לך: Eu te juro repõe o pronome expresso. A nota mantém em aberto o tema de יאמיא.",
 ("II","15"):"PDF53 repete מנך três vezes e conserva נצבת פריא com דן restaurado. A mudança para planta uniformiza o nome com I,1, sem transformar os três membros em menino.",
 ("II","17"):"PDF55 tem שנא ושחת e não tem רטת nesta linha. Alterar acompanha a mesma família no contexto de II,2.11.12; o restante do português é preservado.",
 ("II","18"):"PDF55 encerra a fala com ממללא עמך, vacat e lacuna. A retomada do narrador pertence a II,19.",
 ("II","19"):"PDF55 mostra רטת elevado depois de Lemekh, já na transcrição corrente. Sincronizar a análise, sem nova retificação e sem retirar o [?].",
 ("II","20"):"PDF55 conserva ביצבא ינדע, sem uma partícula de condição separada. Acrescentar [?] registra a dúvida sem substituir a hipótese por uma leitura inglesa.",
 ("II","21"):"PDF55 mostra פליג, מחוין e וכדי שמע. Particípios passivo singular e ativo plural, dativo e e temporal ficam explícitos na análise.",
 ("II","22"):"PDF55 tem רט, seguido do destino e do infinitivo למנדע. A limitação da forma breve é a mesma de II,19; por isso se acrescenta [?], sem novo e não escrito.",
 ("II","23"):"PDF55 conserva רעותה; PDF803 documenta o nome e o sufixo é regular. Fechar só a dúvida lexical, mantendo a lacuna e as dúvidas de Arqabat/Parwayin.",
 ("II","24"):"PDF55 tem [ו]אמר e את[ית], não a oração inteira restaurada. A análise respeita os limites e a primeira pessoa de vim.",
 ("II","26"):"PDF55 conserva דחיל לעליך. O verbete de temor não comprova a regência, que continua marcada; a nota distingue essa dúvida da mera falta de lema.",
}
recusas={
 ("I","26"):"Recusada a troca de [haverá] por [há]: a forma nominal não demonstra futuro, mas a sintaxe perdida também não permite fechar a ligação no presente. Achado preservado em N8 e na auditoria.",
 ("I","27"):"Recusada a supressão do [?]: a raiz provável não resolve a formação breve e a ligação contextual. Mantida N9.",
 ("II","19"):"Recusada a supressão do [?]: רהט é uma família possível, mas a entrada não confirma diretamente רטת. Mantida N14.",
 ("II","25"):"Recusada a troca por direi a ti: o presente performativo é possível no ato de dizer; não se demonstrou um futuro inequívoco nesta fala. A divergência da análise histórica é explicada em N19.",
}
for p in propostas:
    n=p["unidade"].split(",",1)[1]
    chave=(p["coluna"],n)
    baixa=p["confianca"]=="baixa"
    p["estado"]="recusada" if baixa else "aceita"
    p["motivo_conferencia"]=(recusas if baixa else razoes)[chave]
    p["segunda_conferencia"]="09/12/2026: releitura separada, depois do registro das propostas, nas imagens PDF53 e PDF55; mesma sessão, sem segundo agente."
(HERE/"aceitas.json").write_text(json.dumps(propostas,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"Segunda conferência: {sum(p['estado']=='aceita' for p in propostas)} aceitas; {sum(p['estado']=='recusada' for p in propostas)} recusadas")

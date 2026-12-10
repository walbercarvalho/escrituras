# Tabela por capítulo: página onde começa (PDF e impressa) e número de versículos em Dillmann 1851
# (margem) e em Charles 1906. Grava tabela-versiculos.md.
# Contagem de Charles: a camada OCR do PDF de Charles (charles-eventos.json) deu a sequência de
# números de versículo; nos capítulos em que ela diferia de Dillmann, a contagem foi lida na
# imagem da página de Charles (lista VISTOS). Diferenças confirmadas na imagem ficam em CHARLES.
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from mapear import impressa

M = json.load(open(os.path.join(AQUI, "..", "mapa.json"), encoding="utf-8"))
COR = {(c["cap"], c["v"]) for c in json.load(open(os.path.join(AQUI, "..", "correcoes.json"), encoding="utf-8"))}
# capítulo: (versículos em Charles, páginas PDF de Charles abertas, nota)
CHARLES = {
    6: (7, "50, 52", "Charles junta em 6:7 o trecho que Dillmann numera 6:8 (እሉ እሙንቱ ...); o texto etíope de Charles não tem o número 8."),
    28: (3, "104, 106", "Charles abre 28:3 em ያስተርኢ (em Dillmann, p. 17 [PDF 23], linha 31); Dillmann não tem ፫ na margem e o trecho fica em 28:2."),
}
VISTOS = {1: "40, 42", 2: "44", 3: "44", 9: "58, 60, 62", 10: "62, 64, 66, 68", 11: "68", 12: "70",
          13: "70, 72", 14: "72, 76, 78", 15: "78, 80, 82", 16: "82, 84", 17: "84, 86", 18: "86, 88",
          19: "88", 20: "90", 26: "104", 27: "104", 29: "106", 32: "112", 33: "112", 34: "113",
          35: "113", 37: "115", 38: "115, 116", 54: "137", 55: "137, 138", 56: "138, 139, 140",
          57: "140", 60: "146", 61: "146, 147, 148, 149", 67: "158, 159", 73: "176, 177", 75: "181, 182",
          86: "204", 87: "204", 97: "240, 241", 101: "249, 250", 104: "256, 257", 105: "257"}

linhas = ["# 1 Enoque, Dillmann 1851: versículos por capítulo", "",
          "Numeração de trabalho: a da margem de Dillmann 1851. Página PDF e impressa onde o capítulo começa.",
          "Charles 1906: contagem pela camada OCR do PDF de Charles, lida na imagem nos capítulos da coluna "
          "\"páginas de Charles vistas\" (os que o OCR não deixava ler com segurança). Cortes corrigidos à mão: "
          "versículos cujo início foi fixado na imagem (correcoes.json).", "",
          "| cap. | PDF | p. impressa | Dillmann | Charles | páginas de Charles vistas | cortes corrigidos à mão | nota |",
          "|---:|---:|---:|---:|---:|---|---|---|"]
td = tc = 0
for r in M:
    c, n = r["cap"], len(r["versos"])
    ch, pags, nota = CHARLES.get(c, (n, VISTOS.get(c, ""), ""))
    cor = ", ".join(str(v) for (k, v) in sorted(COR) if k == c)
    linhas.append("| %d | %d | %d | %d | %d | %s | %s | %s |" % (c, r["pdf_ini"], impressa(r["pdf_ini"]), n, ch,
                  pags or "OCR", cor, nota))
    td += n
    tc += ch
linhas += ["", "Total: Dillmann %d versículos; Charles %d. Capítulos com contagem diferente: %s."
           % (td, tc, ", ".join(str(c) for c in sorted(CHARLES)))]
open(os.path.join(AQUI, "..", "tabela-versiculos.md"), "w", encoding="utf-8").write("\n".join(linhas) + "\n")
print(td, tc)

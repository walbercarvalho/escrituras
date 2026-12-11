# Trocas de letra conferidas na imagem de Dillmann que entram no texto de trabalho (F37).
# Fonte: diferencas/registro.json (etapa 4): aplica "LET" (85) e "nenhuma das duas" (1, D32);
# "HaCohen" e "dúvida" ficam como HaCohen. Mais EXTRA: erros comuns a HaCohen e LET achados na etapa 4.
# Os arquivos de 01-fontes não mudam; a troca é feita só no texto que vai para fonte/.
import os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(AQUI, "..", "diferencas", "registro.json")
APLICA = ("LET", "nenhuma das duas")
# (capítulo, forma recebida, forma de trabalho, id, motivo)
EXTRA = [(40, "ርኢኢኩ", "ርኢኩ", "X01",
          "40:2: HaCohen e LET têm ርኢኢኩ; a impressão (PDF 28) e o aparato trazem ርኢኩ (etapa 4, registro.md)"),
         (1, "ወይትዋቀስ ፡ ኵሎ ፡ ዘሥጋ", "ወይትዋቀስ ፡ ኵሉ ፡ ዘሥጋ", "X02",
          "1:9: HaCohen e LET têm ኵሎ; a impressão (PDF 7) traz ኵሉ (etapa 5, cap01/retificacoes-transcricao.json)")]

def trocas(cap, t):
    """Lista de (ini, fim, forma_trabalho, id) no texto t de HaCohen do capítulo, em ordem."""
    out = []
    for x in json.load(open(REG, encoding="utf-8")):
        if x["cap"] != cap or x["decide"] not in APLICA:
            continue
        assert t[x["hc_ini"]:x["hc_fim"]] == x["hacohen"], (x["id"], t[x["hc_ini"]:x["hc_fim"]])
        out.append((x["hc_ini"], x["hc_fim"], x["forma_trabalho"], x["id"]))
    for c, rec, trab, i, _ in EXTRA:
        if c == cap:
            assert t.count(rec) == 1, (i, t.count(rec))
            a = t.index(rec)
            out.append((a, a + len(rec), trab, i))
    return sorted(out)

def aplicar(t, ts, a=0, b=None):
    """Aplica ao trecho t[a:b] as trocas com a <= ini < b (inserção no início do trecho entra nele)."""
    b = len(t) if b is None else b
    s, pos, usadas = [], a, []
    for ini, fim, nova, i in ts:
        if a <= ini < b or (ini == fim == b == len(t)):
            assert fim <= b, (i, "troca atravessa o corte")
            s.append(t[pos:ini] + nova)
            pos = fim
            usadas.append(i)
    s.append(t[pos:b])
    return "".join(s), usadas

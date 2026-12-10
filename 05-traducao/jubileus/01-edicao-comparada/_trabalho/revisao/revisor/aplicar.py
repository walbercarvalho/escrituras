"""Etapa 15: aplica as propostas aceitas dos revisores independentes (R1, R2) e as da sessão (S) que estendem
os mesmos achados fora da amostra. Para sem gravar se um trecho não for único. Grava aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent
T = A.parents[1]
ACEITAS = {
    "R1": [0, 1, 2, 3, 7, 10, 13, 14],
    "R2": [0, 1, 2, 4, 5, 6, 7, 8, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23],
}
AJUSTES = {("R1", 14): "[com] o que [há] em todo o meu coração e [com] o que [há] na minha misericórdia"}
RECUSADAS = {}  # nenhuma proposta com troca recusada; achados sem troca vão para o relatório
def s(u, campo, antigo, novo, motivo):
    return {"unidade": u, "frente": "S", "tipo": "sessão", "campo": campo, "antigo": antigo, "novo": novo, "motivo": motivo}
ELE = "ወጸውዐ é masculino: quem chama é Yaaqob; sem o pronome, o português leria Leya (ou a serva) como sujeito. Mesmo achado do revisor em 28:13."
ENTRE = "ማእከሌየ ፡ ወማእከሌከ: a preposição se repete (L083); mesmo achado do revisor em 15:11."
S = [
    s("28:11", "portugues", "e chamou o seu nome Robel", "e ele chamou o seu nome Robel", ELE),
    s("28:14", "portugues", "e chamou o seu nome Lewi", "e ele chamou o seu nome Lewi", ELE),
    s("28:15", "portugues", "; e chamou o seu nome Yehuda", "; e ele chamou o seu nome Yehuda", ELE),
    s("28:18", "portugues", "e chamou o seu nome Dan", "e ele chamou o seu nome Dan", ELE),
    s("28:22", "portugues", "e chamou o seu nome Yesakor", "e ele chamou o seu nome Yesakor", ELE),
    s("1:5", "portugues", "entre mim e ti hoje", "entre mim e entre ti hoje", ENTRE),
    s("15:4", "portugues", "entre mim e ti,", "entre mim e entre ti,", ENTRE),
    s("15:9", "portugues", "entre mim e ti, e entre", "entre mim e entre ti, e entre", ENTRE),
    s("49:1", "nota_titulo", "imolar", "abater", "O texto diz abatas; mesmo achado do revisor no título de 49:12."),
    s("15:11", "nota", "sem diferença de sentido que pedisse ajuste.",
      "sem diferença de sentido que pedisse ajuste. ተከሰቡ (duas vezes): imperativo plural de ተከስበ, passivo-reflexivo, circuncidai-vos (Leslau kasaba I, takasba p.295/PDF347, imagem aberta pelo revisor independente); o português dá o ativo circuncidai, com ሮስክሙ e ቍልፈተክሙ como objeto; o ativo vem em 15:12, ትከስብዎ. ሮስ: macho, primeira ocorrência do livro (também 15:12, 15:14 e 47:2; Leslau ros p.477/PDF529, pelo glossário). ማእከሌየ ፡ ወማእከሌክሙ: entre mim e entre vós, preposição repetida.",
      "Achados do revisor independente em 15:11 (voz de ተከሰቡ e primeira ocorrência de ሮስ), registrados na nota."),
]
ap, docs = [], {}
def dados(u):
    c = int(u.split(":")[0])
    if c not in docs:
        docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return {r["unidade"]: r for r in docs[c]["registros"]}
def aplica(p, novo, origem):
    r = dados(p["unidade"])[p["unidade"]]
    assert r[p["campo"]].count(p["antigo"]) == 1, (origem, p["unidade"], p["antigo"][:40])
    r[p["campo"]] = r[p["campo"]].replace(p["antigo"], novo)
    ap.append({"origem": origem, "unidade": p["unidade"], "campo": p["campo"], "antigo": p["antigo"], "novo": novo})
for chave, idx in ACEITAS.items():
    ps = json.loads((A / f"propostas-{chave}.json").read_text(encoding="utf-8"))
    for i in idx:
        assert ps[i]["antigo"], (chave, i)
        aplica(ps[i], AJUSTES.get((chave, i), ps[i]["novo"]), f"{chave} #{i}")
for i, p in enumerate(S):
    aplica(p, p["novo"], f"S #{i}")
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "propostas-S.json").write_text(json.dumps(S, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(ap), "trocas")

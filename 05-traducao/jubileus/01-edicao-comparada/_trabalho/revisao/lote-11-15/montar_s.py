"""Propostas da sessão principal (S) para o lote 11-15 e decisões sobre as propostas A."""
import json, pathlib
A = pathlib.Path(__file__).parent
def P(u, campo, antigo, novo, motivo, evid, tipo="palavra caída"):
    return {"unidade": u, "frente": "S", "tipo": tipo, "campo": campo, "antigo": antigo, "novo": novo,
            "motivo": motivo, "evidencia": evid, "confianca": "alta"}
s = {
 "11": [
  P("11:15", "portugues", "antes que a sua filha concebesse um filho", "antes que fosse concebido o filho de sua filha",
    "ይፀነስ é o imperfeito de taḍansa, ser concebido, 3ª masculino singular; o sujeito é ወልደ ፡ ወለቱ, o filho da filha dele. A leitura ela concebesse segue Gênesis e o ms. 38 (ትፀነስ).",
    "CSCO510 p.70/PDF87 linha 3, imagem aberta; Leslau ḍansa p.151/PDF203, taḍansa 'be conceived', imagem aberta", "forma verbal"),
  P("11:15", "nota", "sem diferença de sentido que pedisse ajuste.",
    "sem diferença de sentido que pedisse ajuste. Revisão de 09/12/2026: ይፀነስ é o imperfeito de taḍansa, ser concebido (Leslau ḍansa p.151/PDF203, imagem aberta), 3ª pessoa masculina; o sujeito é ወልደ ፡ ወለቱ, o filho da filha dele, como no apoio (before his daughter's son was conceived). O rascunho dizia antes que a sua filha concebesse um filho, leitura de Gênesis e do ms. 38, que tem ትፀነስ (aparato de CSCO510 p.70/PDF87).",
    "Acompanha a troca.", "Leslau p.151/PDF203; CSCO510 p.70/PDF87", "nota"),
 ],
 "13": [
  P("13:6", "portugues", "videiras, figueiras, romãzeiras, árvore de balan[?], carvalho, terebinto, árvores de oliva, cedro, cipreste, libanos[?] e todas",
    "videiras, e figueiras, e romãzeiras, árvore de balan[?], e carvalho, e terebinto, e árvores de oliva, e cedro, e cipreste, e libanos[?], e todas",
    "F51: cada ወ da lista tem o seu e; ዕፀ ፡ ባላን não tem ወ.", "ge’ez de trabalho 13:6, conferido contra CSCO510 p.78/PDF95 na retificação de 08/12"),
  P("13:14", "portugues", "em ovelhas, em bois, em jumentos, em cavalos, em camelos, em servos, em servas, em prata e em ouro",
    "em ovelhas, e em bois, e em jumentos, e em cavalos, e em camelos, e em servos, e em servas, e em prata, e em ouro",
    "F51: ወበ em cada membro depois do primeiro.", "ge’ez de trabalho 13:14"),
  P("13:23", "portugues", "Sadom, Adama e Seboem", "Sadom, e Adama, e Seboem", "F51: ወአዳማሃ ፡ ወሴቦኤም.", "ge’ez de trabalho 13:23"),
  P("13:26", "portugues", "da semente, do vinho, do azeite, dos bois e das ovelhas", "da semente, e do vinho, e do azeite, e dos bois, e das ovelhas",
    "F51: ወእም em cada membro depois do primeiro.", "ge’ez de trabalho 13:26"),
 ],
 "15": [
  P("15:22", "nota", "sem diferença de sentido que pedisse ajuste.",
    "sem diferença de sentido que pedisse ajuste. ወዐርገ: o ወ liga a oração principal ao gerúndio ወፈጺሞ (tendo acabado... e subiu); o português marca a ligação pela vírgula e não repete o e.",
    "Exceção da F51 explicada em nota.", "ge’ez de trabalho 15:22", "nota"),
 ],
}
for c, lst in s.items():
    (A / f"propostas-{c}-S.json").write_text(json.dumps(lst, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
def tudo(c, fora=()):
    n = len(json.loads((A / f"propostas-{c}-A.json").read_text(encoding="utf-8")))
    return [i for i in range(n) if i not in fora]
aceitas = {
 "11-A": tudo("11", (18, 19, 20, 21, 22, 23, 24)), "11-S": [0, 1],
 "12-A": tudo("12", (9, 10, 11)),
 "13-A": tudo("13", (13, 14, 15)), "13-S": [0, 1, 2, 3],
 "14-A": tudo("14", (7, 8, 9, 10, 11)),
 "15-A": tudo("15", (14, 15, 16)),
 "ajustes": [{"cap": "15-A", "indice": 7, "novo": "E sobre Esrael, porém, não deu poder a ninguém, nem anjo nem espírito"}],
 "recusadas": [],
}
(A / "aceitas.json").write_text(json.dumps(aceitas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in aceitas.items()})

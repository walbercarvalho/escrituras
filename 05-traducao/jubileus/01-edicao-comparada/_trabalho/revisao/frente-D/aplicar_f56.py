"""F56: Tosaka (acréscimo) na primeira ocorrência do livro (32:27), com a nota acertada."""
import json, pathlib
T = pathlib.Path(__file__).resolve().parents[2]
p = T / "jubileus-32-dados.json"
d = json.loads(p.read_text(encoding="utf-8"))
trocas = [
 ("32:27", "portugues", "e chamou o seu nome Tosaka, pois", "e chamou o seu nome Tosaka (acréscimo), pois"),
 ("32:27", "nota", "O nome fica transliterado, como forma registrada; o critério entre traduzir e transliterar nomes explicados pelo texto (aqui Tosaka; em 32:33 Filho da Minha Dor) fica para Walber.",
  "O nome fica na forma do texto, com o sentido entre parênteses na primeira ocorrência, Tosaka (acréscimo), por decisão de Walber (F56). Leslau, wassaka, registra tawsāk, addition (p.619/PDF671, imagem aberta); a forma ቶሳከ, com aw contraído em o, não está impressa no verbete. Em 32:33, Filho da Minha Dor fica traduzido, porque no ge’ez são palavras comuns, como os poços de 24:19-20."),
]
por = {r["unidade"]: r for r in d["registros"]}
for u, campo, a, b in trocas:
    assert por[u][campo].count(a) == 1, (u, campo)
    por[u][campo] = por[u][campo].replace(a, b)
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(trocas))

# registro de termos do capítulo: o critério deixou de estar pendente
t = p.read_text(encoding="utf-8")
a = "Tosaka (critério para nome explicado pelo texto pendente para Walber)"
b = "Tosaka (acréscimo, F56)"
assert t.count(a) == 1, t.count(a)
p.write_text(t.replace(a, b), encoding="utf-8")
print("termos ok")

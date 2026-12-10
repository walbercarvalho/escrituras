"""O capítulo 1 em Markdown não sai do gerador (gerar-html-jubileus.py pula o 1): leva a troca de 1:5 à mão."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[3] / "jubileus-01.md"
t = p.read_text(encoding="utf-8")
a = "a ordenação que eu estabeleço entre mim e ti hoje"
assert t.count(a) == 1
p.write_text(t.replace(a, "a ordenação que eu estabeleço entre mim e entre ti hoje"), encoding="utf-8", newline="\n")
print("ok")

"""Acrescenta a REVISAO-PENDENTE.md a seção da releitura A dos capítulos 47 a 50 (F55). Nenhuma marca [?] mudou."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[5]
L = "05-traducao/jubileus/01-edicao-comparada"
rp = R / "REVISAO-PENDENTE.md"
t = rp.read_text(encoding="utf-8")
assert "Jubileus 47-50: releitura A" not in t
t = t.rstrip("\n") + f"""

## Jubileus 47-50: releitura A, 10/12/2026 (F55)

Frente A (releitura palavra por palavra) nos capítulos 47 a 50, contra o impresso CSCO510 em imagem. 40 trocas (38 dos leitores e 2 da sessão), 2 recusadas; nenhuma marca [?] entrou ou saiu (o livro segue com 185). Relatório: [releitura 47-50]({L}/_trabalho/revisao/lote-47-50-A/RELATORIO.md).

Achados sem troca, para revisão futura: 50:12 ወእመሂ ... ወእመሂ e 50:8 ወእመኒ, disjuntivos sem e; -ሂ e -ኒ depois de ዘ e de pronome (50:8, 50:12, 49:7, 49:15, 49:22); ሕዝብ singular com verbo plural (48:14, 49:16); 48:18 ተቀንዩ; o -ኬ de 48:10; 47:4, 47:8 e 47:12, pronome sem colchetes; 48:12 apesar de por በ; 49:9 እንዘ ፡ ንጹሕ vertido por relativo; 49:13 ወአልቦ ፡ ሰቢረ existencial vertido por jussivo; 50:8 e 50:12, perfeito vertido por futuro do subjuntivo.
"""
rp.write_text(t, encoding="utf-8")
print("ok")

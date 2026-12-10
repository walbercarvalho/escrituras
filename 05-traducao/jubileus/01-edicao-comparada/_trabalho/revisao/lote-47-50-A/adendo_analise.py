"""Acrescenta às análises de 48, 49 e 50 as leituras que a releitura A (F55) trocou (L091). O 47 não teve troca."""
import pathlib
T = pathlib.Path(__file__).resolve().parents[2]
CAB = "\n\n### Releitura A (F55), 10/12/2026\n\nValem também estas leituras ([relatório da releitura 47-50](revisao/lote-47-50-A/RELATORIO.md)):\n\n"
AD = {
 48: ["48:4, 48:5, 48:18: cada ወ de lista tem o seu e (ወላዕለ três vezes; ወበቈርነነዓት, ወበትንንያ; ወንዋየ ፡ ወርቅ).",
      "48:7: መጽአ ፡ ውስተ ፡ ምድረ, vieram à terra; ውስተ não é sobre.",
      "48:10: ፈውሰ é o acusativo de ፈውስ; ወፈውሰ é e a cura. O contraste vem do -ሰ de እከየሰኬ: O mal, porém, ...; o -ኬ fica sem par.",
      "48:14: ወወረዎሙ, e Egziabher os lançou: o primeiro ወ é conjunção de apódose; o segundo é da raiz ወረወ.",
      "48:16: ወከመ ፡ ይዴግኑ, e para que perseguissem: ከመ repetido."],
 49: ["49:1: ትግበር sem sufixo de objeto no impresso (ትግበሮ só em 12 17 44): que [a] faças.",
      "49:2: ላእኪት, criada, como ለአኪት em 28:3, 44:19 e 44:27.",
      "49:6, 49:17: ወይባርክ e bendizendo; ወላዕለ e para cima.",
      "49:9: ወለሰቲይ e para beber; ወይሠረው e seja extirpado (apódose); ወኀጢአተ e esse homem tomará.",
      "49:13, 49:14: ወኢይከውን, e não convém que, como em 49:12.",
      "49:18: ወይኩኑ, e estejam vindo (apódose).",
      "49:21: ወእመ ፡ አኮ, e, se não, como 46:13; o sentido é ou.",
      "49:23: ገበርክምዋ, a fizestes: o -ዋ retoma ዛተ ፡ በዓለ."],
 50: ["50:2: ወዓመቶሰ, e o ano dele, porém.",
      "50:5, 50:7: cada ወ de lista tem o seu e.",
      "50:9, 50:10: ለ e ወ repetidos nos infinitivos: para comer e para beber e para ...",
      "50:12: ወእመሂ ... ወእመሂ fica seja ... seja, correlação disjuntiva, como ወእመኒ ou em 50:8; ponto para Walber."],
}
for c, itens in AD.items():
    p = T / f"jubileus-{c}-analise.md"
    t = p.read_text(encoding="utf-8")
    assert "## Revisão F49" in t and "Releitura A (F55)" not in t
    p.write_text(t.rstrip("\n") + CAB + "\n".join(f"- {i}" for i in itens) + "\n", encoding="utf-8")
print("ok")

"""Acrescenta a GLOSSARIO.md a seção da releitura A dos capítulos 47 a 50 (F55)."""
import pathlib
g = pathlib.Path(__file__).resolve().parents[5] / "GLOSSARIO.md"
t = g.read_text(encoding="utf-8")
assert "releitura A dos capítulos 47-50" not in t
t = t.rstrip("\n") + """

## Jubileus: releitura A dos capítulos 47-50, 10/12/2026 (F55)

Releitura palavra por palavra contra o impresso CSCO510, pelo método F50, F51 e F52, depois do lote 46-50. Relatório: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-47-50-A/RELATORIO.md.

- ላእኪት: criada, 49:2, outra grafia de ለአኪት (28:3, 44:19, 44:27), feminino de laʾāki (Leslau p.303/PDF355, pelo glossário). Era serva.
- ወእመ ፡ አኮ: e, se não, 49:21, como ወእመ ፡ አኮሰ de 46:13; o sentido é ou, e a nota o diz. Era ou.
- ፈውሰ: a cura, 48:10, acusativo de ፈውስ; o ሰ final não é a partícula. ወፈውሰ é e a cura; o -ሰ de እከየሰኬ dá porém (O mal, porém, ...). Era mas a cura.
- ውስተ com መጽአ: a, ao (vieram à terra, 48:7), como 12:17 e 13:1. Era sobre.
- ኢይከውን com verbo: não convém que, também em 49:13 e 49:14, como 49:12.
- ወእመሂ ... ወእመሂ: seja ... seja, 50:12, correlação disjuntiva, sem e, como ወእመኒ ou em 20:4, 30:7 e 50:8. As duas propostas de e seja foram recusadas.
- ወ de lista, de apódose e ለ repetido: aplicados em 48:4, 48:5, 48:14, 48:16, 48:18, 49:6, 49:9, 49:17, 49:18, 50:5, 50:7, 50:9 e 50:10 (F51, L083).

Pontos levantados e não decididos, para Walber: ወእመሂ e ወእመኒ disjuntivos sem e (50:8, 50:12); -ሂ e -ኒ depois de ዘ e de pronome (50:8, 50:12; ወአንተኒ 49:7 e 49:22, ወአንተሂ 49:15); ሕዝብ singular com verbo plural (48:14, 49:16); 48:18 ተቀንዩ; o -ኬ de 48:10; pronome sem colchetes em 47:4, 47:8 e 47:12; perfeito vertido por futuro do subjuntivo em lei (50:8 አንሥአ, 50:12 አሥገረ, já anotado em 49:17 e 49:19).
"""
g.write_text(t, encoding="utf-8")
print("ok")

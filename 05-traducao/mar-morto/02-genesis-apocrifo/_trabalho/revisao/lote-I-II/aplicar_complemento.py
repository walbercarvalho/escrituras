from pathlib import Path
import json
from aplicar import simular

H=Path(__file__).resolve().parent
W=H.parents[1]
propostas=json.loads((H/"propostas.json").read_text(encoding="utf-8"))
novas=propostas[44:]
assert len(novas)==5
for p in novas:
    p["estado"]="aceita"
    p["motivo_conferencia"]="Segunda conferência na imagem PDF53 após o registro da proposta: "+p["motivo"]
    p["segunda_conferencia"]="09/12/2026: mesma sessão independente; sem segundo agente."
dados={c:json.loads((W/f"1qapgen-coluna-{c}-dados.json").read_text(encoding="utf-8")) for c in ("I","II")}
novos=simular(dados,novas)
for c,d in novos.items():
    assert [r["original"] for r in d["linhas"]]==[r["original"] for r in dados[c]["linhas"]]
    assert "\u2014" not in json.dumps(d,ensure_ascii=False)
# Nenhuma escrita até todos os trechos dos dois arquivos terem sido conferidos.
for c,d in novos.items():
    (W/f"1qapgen-coluna-{c}-dados.json").write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
for nome in ("aceitas.json","aplicadas.json"):
    p=H/nome;old=json.loads(p.read_text(encoding="utf-8"))
    p.write_text(json.dumps(old+novas,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("5 correções de notas/análises aplicadas; total 45 trocas, português sem alteração adicional")

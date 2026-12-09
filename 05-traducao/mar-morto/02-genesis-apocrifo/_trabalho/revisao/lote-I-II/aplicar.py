"""Pré-confere todas as trocas em memória. Se houver falha, nenhum dado é gravado."""
from pathlib import Path
import copy
import hashlib
import json

HERE=Path(__file__).resolve().parent
WORK=HERE.parents[1]
def simular(dados,propostas):
    resultado=copy.deepcopy(dados)
    for p in propostas:
        if p["estado"]!="aceita": continue
        grupo,chave,campo=p["campo"].split(".")
        itens=resultado[p["coluna"]][grupo]
        registro=next(r for r in itens if str(r["numero" if grupo=="linhas" else "id"])==chave)
        assert registro[campo].count(p["antigo"])==1, p["id"]+": trecho antigo não é único"
        registro[campo]=registro[campo].replace(p["antigo"],p["novo"],1)
    return resultado

def main():
    propostas=json.loads((HERE/"aceitas.json").read_text(encoding="utf-8"))
    caminhos={c:WORK/f"1qapgen-coluna-{c}-dados.json" for c in ("I","II")}
    dados={c:json.loads(p.read_text(encoding="utf-8")) for c,p in caminhos.items()}
    antes=json.loads((HERE/"antes.json").read_text(encoding="utf-8"))
    for c,p in caminhos.items(): assert hashlib.sha256(p.read_bytes()).hexdigest()==antes[c]["sha256"], "Dados mudaram desde a leitura inicial"
    # Confere também o comportamento obrigatório de recusa sem gravação.
    teste=copy.deepcopy(propostas);teste[0]["antigo"]="TRECHO_INEXISTENTE_TESTE"
    try: simular(dados,teste)
    except AssertionError: pass
    else: raise AssertionError("O pré-exame deveria ter rejeitado a troca inválida")
    novos=simular(dados,propostas)
    for c in dados:
        assert [r["original"] for r in dados[c]["linhas"]]==[r["original"] for r in novos[c]["linhas"]]
        assert len(dados[c]["linhas"])==len(novos[c]["linhas"])
        novos[c]["revisao_2026_12_09"]={"lote":"I-II","estado":"rascunho revisto; aprovação de Walber pendente","relatorio":"revisao/lote-I-II/RELATORIO.md"}
    serializados={c:json.dumps(d,ensure_ascii=False,indent=2)+"\n" for c,d in novos.items()}
    assert all("\u2014" not in s for s in serializados.values())
    # A escrita só começa depois de todos os exames dos dois arquivos.
    for c,s in serializados.items(): caminhos[c].write_text(s,encoding="utf-8",newline="\n")
    aplicadas=[p for p in propostas if p["estado"]=="aceita"]
    (HERE/"aplicadas.json").write_text(json.dumps(aplicadas,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"{len(aplicadas)} trocas aplicadas nos dois arquivos; originais preservados; pré-exame de falha aprovado")

if __name__=="__main__": main()

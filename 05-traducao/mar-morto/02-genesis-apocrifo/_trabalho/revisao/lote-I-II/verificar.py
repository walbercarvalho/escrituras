"""Confere correspondência dos arquivos, sem declarar validação filológica."""
from pathlib import Path
from html.parser import HTMLParser
import copy
import collections
import hashlib
import json
import re
import subprocess
from aplicar import simular

H=Path(__file__).resolve().parent
W=H.parents[1]
B=W.parent
R=next(p for p in H.parents if (p/"CATALOGO.md").is_file())
def ler(p):return json.loads(p.read_text(encoding="utf-8"))
class Estudo(HTMLParser):
    def __init__(self):super().__init__();self.a=None;self.p=None;self.texto=[];self.valores={};self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="article":self.a=a.get("id")
        if tag=="p" and self.a:
            self.p=a.get("class","texto");self.texto=[]
    def handle_data(self,t):
        if self.p is not None:self.texto.append(t)
    def handle_endtag(self,tag):
        if tag=="p" and self.a and self.p is not None:
            self.valores[(self.a,self.p)]="".join(self.texto).strip();self.p=None
        if tag=="article":self.a=None

class Fluido(HTMLParser):
    def __init__(self):super().__init__();self.a=None;self.n=0;self.texto=[];self.valores={};self.duvidas=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="sup" and a.get("class")=="d":self.duvidas+=1
        if tag=="span":
            if self.a:self.n+=1
            elif a.get("class")=="vs":self.a=a["id"];self.n=1;self.texto=[]
    def handle_data(self,t):
        if self.a:self.texto.append(t)
    def handle_endtag(self,tag):
        if tag=="span" and self.a:
            self.n-=1
            if not self.n:self.valores[self.a]="".join(self.texto);self.a=None

def main():
    base=ler(H/"base-historica.json")["commit"]
    estudo=Estudo();html=(B/"1qapgen-leitura.html").read_text(encoding="utf-8");estudo.feed(html)
    fluid=Fluido();fh=(B/"1qapgen-leitura-fluida.html").read_text(encoding="utf-8");fluid.feed(fh)
    assert len(estudo.ids)==len(set(estudo.ids)),"IDs repetidos no HTML de estudo"
    total=notas=marcas=regduvida=0
    todos=[]
    for p in sorted(W.glob("*-dados.json")):
        d=ler(p)
        if "unidades" in d:
            md=(B/"1q20-fragmentos.md").read_text(encoding="utf-8")
            unidades=[(f"1Q20-{u['fragmento']}",u["linhas"]) for u in d["unidades"]];prefixonota="1Q20"
        else:
            c=d["coluna"];md=(B/f"1qapgen-coluna-{c}.md").read_text(encoding="utf-8")
            unidades=[(c,d["linhas"])];prefixonota=c
        todos.append((p,d))
        for c,linhas in unidades:
            for r in linhas:
                total+=1;marcas+=r["portugues"].count("[?]");regduvida+="[?]" in r["portugues"]
                ident=f"linha-{c}-{r['numero']}"
                assert estudo.valores[(ident,"translation")]==r["portugues"],ident+" português"
                assert estudo.valores[(ident,"original")]==r["original"],ident+" original"
                assert r["portugues"] in md,ident+" Markdown português"
                assert r["original"] in md,ident+" Markdown original"
                assert f"v{c}-{r['numero']}" in fluid.valores,ident+" leitor"
        for n in d["notas"]:
            notas+=1;ident=f"nota-{prefixonota}-{n['id']}"
            assert estudo.valores[(ident,"texto")]==n["texto"],ident+" HTML"
            assert n["texto"] in md,ident+" Markdown"
        assert "\u2014" not in md,str(p)+" travessão no Markdown"
    assert total==350 and notas==207
    assert len(fluid.valores)==total and fluid.duvidas==marcas
    assert "\u2014" not in html and "\u2014" not in fh
    assert "e com a planta" in fluid.valores["vI-1"]
    assert "Eu te juro" in fluid.valores["vII-14"]
    assert "a planta" in fluid.valores["vII-15"]
    assert "se alterou e se desfigurou" in fluid.valores["vII-17"]
    assert "se quisesse ?" in fluid.valores["vII-20"]
    assert "correu ?" in fluid.valores["vII-22"]
    assert "sua vontade" in fluid.valores["vII-23"]
    # Reconstitui os dados a partir do histórico e das trocas registradas.
    antes={}
    for c in ("I","II"):
        rel=(W/f"1qapgen-coluna-{c}-dados.json").relative_to(R).as_posix()
        raw=subprocess.run(["git","show",f"{base}:{rel}"],cwd=R,capture_output=True,check=True).stdout
        assert hashlib.sha256(raw).hexdigest()==ler(H/"antes.json")[c]["sha256"]
        antes[c]=json.loads(raw.decode("utf-8"))
    aplicadas=ler(H/"aplicadas.json")
    teste=copy.deepcopy(aplicadas);teste[-1]["antigo"]="TRECHO_INEXISTENTE_NO_FIM"
    hashes={c:hashlib.sha256((W/f"1qapgen-coluna-{c}-dados.json").read_bytes()).hexdigest() for c in antes}
    copia=copy.deepcopy(antes)
    try:simular(antes,teste)
    except AssertionError:pass
    else:raise AssertionError("A última troca inválida deveria ter impedido a aplicação")
    assert antes==copia
    assert all(hashlib.sha256((W/f"1qapgen-coluna-{c}-dados.json").read_bytes()).hexdigest()==hashes[c] for c in antes)
    esperado=simular(antes,aplicadas)
    for c in antes:
        atual=ler(W/f"1qapgen-coluna-{c}-dados.json")
        esperado[c]["revisao_2026_12_09"]=atual["revisao_2026_12_09"]
        assert atual==esperado[c],c+" alterações fora do registro"
        pend=ler(W/f"1qapgen-coluna-{c}-revisao-pendente.json")
        assert len({p["id"] for p in pend})==len(pend)
        for linha in atual["linhas"]:
            ps=[p for p in pend if p["linha"]==linha["numero"]]
            assert len(ps)==linha["portugues"].count("[?]")
            assert all(p["original"]==linha["original"] and p["proposta_portuguesa"]==linha["portugues"] for p in ps)
    # Nenhuma outra coluna ou o apêndice teve dados modificados por este lote.
    for p,d in todos:
        if d.get("coluna") in ("I","II"):continue
        rel=p.relative_to(R).as_posix()
        raw=subprocess.run(["git","show",f"{base}:{rel}"],cwd=R,capture_output=True,check=True).stdout
        assert json.loads(raw.decode("utf-8"))==d,str(p)+" fora do lote"
    assert all(x["igual"] for x in ler(H/"integridade-fontes.json")["arquivos"])
    estante=(R/"05-traducao/estante.html").read_text(encoding="utf-8")
    assert "mar-morto/02-genesis-apocrifo/1qapgen-leitura-fluida.html" in estante
    resultado=dict(data="09/12/2026",base_historica=base,registros=total,notas=notas,marcas=marcas,registros_com_duvida=regduvida,
        leitor_registros=len(fluid.valores),leitor_marcas=fluid.duvidas,trocas=len(aplicadas),falhas=0,
        teste_trecho_inexistente="Primeira troca inválida recusada em aplicar.py; última troca inválida recusada neste script, sem mudar os arquivos nem os dados de entrada",
        verificacoes=["350 pares aramaico/português iguais aos dados no HTML", "350 registros portugueses e 207 notas presentes nos Markdown", "207 notas iguais aos dados no HTML", "350 registros e 128 marcas no leitor", "45 trocas reconstituem exatamente os dois dados atuais", "originais e dados das demais colunas preservados", "pendências correspondem aos marcadores atuais", "sem U+2014 nas entregas", "três fontes com hashes preservados"],
        limite="Conferência estrutural, não validação filológica; não houve teste visual do HTML nem de celular.")
    (H/"verificacao.json").write_text(json.dumps(resultado,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Verificação: {total} registros, {notas} notas, {marcas} marcas em {regduvida} registros; 0 falhas")

if __name__=="__main__":main()

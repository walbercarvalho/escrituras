"""Confere as entregas e reconstitui as operações, sem aprovar a filologia."""
import collections
import copy
import json
import re
import subprocess
import urllib.parse
from rotina import ROOT, BOOK, WORK, REV, read, dump, sha, module, Estudo, Fluido

cols=['I','II','V','VI','VII','X','XI','XII','XIII','XIV','XV','XVI','XVII','XIX','XX','XXI','XXII']
lots=['I-II','V-VI-VII','X-XI-XII-XIII-XIV','XV-XVI-XVII','XIX-XX','XXI-XXII','apendice-1Q20','X']
base=read(REV/'lote-I-II/base-historica.json')['commit']
def historical(p):
    return subprocess.run(['git','show',f'{base}:{p.relative_to(ROOT).as_posix()}'],cwd=ROOT,capture_output=True,check=True).stdout

study=Estudo();study.feed((BOOK/'1qapgen-leitura.html').read_text(encoding='utf-8'))
fluid=Fluido();fluid.feed((BOOK/'1qapgen-leitura-fluida.html').read_text(encoding='utf-8'))
assert len(study.ids)==len(set(study.ids))
records=notes=marks=uncertain=words=0
allpending=[];current={};initial={}
rp=(ROOT/'REVISAO-PENDENTE.md').read_text(encoding='utf-8')
for c in cols+['1Q20']:
    stem=f'1qapgen-coluna-{c}' if c!='1Q20' else '1q20-fragmentos'
    p=WORK/f'{stem}-dados.json';d=read(p);current[c]=d;initial[c]=json.loads(historical(p).decode('utf-8'))
    assert d.get('revisao_2026_12_09'),c
    md=(BOOK/f'{stem}.md').read_text(encoding='utf-8')
    original=(WORK/f'{stem}-original.txt').read_text(encoding='utf-8')
    pending=read(WORK/f'{stem}-revisao-pendente.json');allpending+=pending
    units=[(c,d['linhas'])] if c!='1Q20' else [(u['fragmento'],u['linhas']) for u in d['unidades']]
    for unit,rows in units:
        for row in rows:
            tag=unit if c!='1Q20' else f'1Q20-{unit}'
            ident=f"linha-{tag}-{row['numero']}"
            records+=1;marks+=row['portugues'].count('[?]');uncertain+='[?]' in row['portugues']
            words+=bool(re.search('[\u05d0-\u05ea]',row['original']))
            assert study.valores[(ident,'original')]==row['original'],ident
            assert study.valores[(ident,'translation')]==row['portugues'],ident
            assert row['original'] in md and row['portugues'] in md,ident
            assert row['original'] in original,ident+' arquivo original'
            assert f"v{tag}-{row['numero']}" in fluid.valores,ident
            ps=[x for x in pending if x['linha']==row['numero'] and (c!='1Q20' or x['fragmento']==unit)]
            assert len(ps)==row['portugues'].count('[?]'),ident+' pendências'
            assert [x['ocorrencia'] for x in ps]==list(range(1,len(ps)+1)),ident
            assert all(x['original']==row['original'] and x['proposta_portuguesa']==row['portugues'] for x in ps),ident
    for note in d['notas']:
        notes+=1
        assert study.valores[(f"nota-{c}-{note['id']}",'texto')]==note['texto']
        assert note['texto'] in md
assert (records,words,notes,marks,uncertain)==(350,307,207,120,95)
assert len(fluid.valores)==350 and fluid.duvidas==120
assert len(allpending)==120 and len({p['id'] for p in allpending})==120
for p in allpending:assert rp.count('| '+p['id']+' |')==1,p['id']+' índice global'
closed=read(REV/'marcas-fechadas.json');assert len(closed)==17
assert not {p['id'] for p in closed}&{p['id'] for p in allpending}
for p in closed:assert '| '+p['id']+' |' not in rp,p['id']

# Reproduz a transformação autorizada do leitor, incluindo sua tabela de nomes.
m=module(ROOT/'ferramentas/leitura-fluida/gerar.py','fluido_verificacao_final')
cfg=next(f for f in read(ROOT/'ferramentas/leitura-fluida/livros.json') if f['id']=='1qapgen')
cfg['_pasta']=BOOK
namespath=ROOT/'ferramentas/leitura-fluida/nomes/1qapgen.tsv'
sections,n=m.livro_rolo(cfg,m.Nomes(namespath),collections.Counter())
expectedfluid=Fluido();expectedfluid.feed(''.join(sections))
assert expectedfluid.valores==fluid.valores and expectedfluid.duvidas==fluid.duvidas
assert n==17
assert sha(namespath)==read(REV/'lote-I-II/nomes-conferidos.json')['sha256']
onom=WORK/'1qapgen-XXI-XXII-propostas-onomasticas.json'
assert onom.read_bytes()==historical(onom) and len(read(onom))==50

proposals=[]
for lot in lots:proposals+=read(REV/f'lote-{lot}/aceitas.json')
assert len(proposals)==348
accepted=[p for p in proposals if p['estado']=='aceita'];assert len(accepted)==333
assert all(p['confianca']!='baixa' for p in accepted)
def replay(before,changes):
    result=copy.deepcopy(before)
    for p in changes:
        c=p['coluna'];parts=p['campo'].split('.')
        if parts[0]=='unidades':
            u=next(u for u in result[c]['unidades'] if u['fragmento']==parts[1])
            row=next(r for r in u['linhas'] if str(r['numero'])==parts[2]);attr=parts[3]
        else:
            group,key,attr=parts
            row=next(r for r in result[c][group] if str(r['numero' if group=='linhas' else 'id'])==key)
        assert row[attr].count(p['antigo'])==1,(p['unidade'],p['campo'])
        row[attr]=row[attr].replace(p['antigo'],p['novo'],1)
    return result
before=copy.deepcopy(initial);invalid=copy.deepcopy(accepted);invalid[-1]['antigo']='TRECHO_INEXISTENTE_TESTE_FINAL'
try:replay(initial,invalid)
except AssertionError:pass
else:raise AssertionError('Ensaio aceitou última troca inexistente')
assert initial==before
expected=replay(initial,accepted)
for c in current:
    expected[c]['revisao_2026_12_09']=current[c]['revisao_2026_12_09']
    assert expected[c]==current[c],c+' alteração fora das propostas'

integrity=[]
for item in read(REV/'lote-I-II/integridade-fontes.json')['arquivos']:
    actual=sha(ROOT/item['arquivo']);assert actual==item['esperado'],item['arquivo']
    integrity.append(dict(arquivo=item['arquivo'],sha256=actual,preservado=True))
scanned=[]
paths=[p for p in BOOK.rglob('*') if p.is_file() and p.suffix in {'.md','.json','.html','.py','.txt'} and '__pycache__' not in p.parts]
paths += [ROOT/p for p in ['CATALOGO.md','DIARIO.md','FILA.md','GLOSSARIO.md','LICOES.md','PROGRESSO.md','REVISAO-PENDENTE.md','ferramentas/gerar-html-1qapgen.py']]
for p in paths:
    s=p.read_text(encoding='utf-8');assert '\u2014' not in s,str(p)
    scanned.append(p.relative_to(ROOT).as_posix())
summary=read(REV/'resumo-final.json')
assert (summary['registros'],summary['notas'],summary['marcas'],summary['registros_com_duvida'])==(350,207,120,95)
linkpaths=[BOOK/'balanco.md']+list(REV.glob('*.md'))+[REV/f'lote-{lot}/RELATORIO.md' for lot in lots]
linkcount=0
for p in linkpaths:
    for dest in re.findall(r'\]\(([^\n)]+)\)',p.read_text(encoding='utf-8')):
        if re.match(r'[a-z]+://',dest):continue
        target=urllib.parse.unquote(dest.split('#')[0])
        if target:
            assert (p.parent/target).exists(),(str(p),target)
            linkcount+=1
assert 'mar-morto/02-genesis-apocrifo/1qapgen-leitura-fluida.html' in (ROOT/'05-traducao/estante.html').read_text(encoding='utf-8')
result=dict(data='10/12/2026',base_historica=base,registros=records,com_palavras=words,notas=notes,marcas=marks,registros_com_duvida=uncertain,
    propostas=348,aplicadas_reconstituidas=333,recusadas=15,fechadas=17,novas=9,falhas=0,
    verificacoes=['Originais, português e notas iguais entre dados, Markdown e HTML de estudo','Leitor corresponde integralmente à transformação autorizada dos dados','Pendências correspondem aos marcadores e ao índice global','333 operações reconstituem os 18 arquivos de dados a partir do histórico','Última troca inválida recusada em memória sem modificar entrada','Tabela de nomes e cinquenta propostas onomásticas preservadas','Fontes preservadas por SHA-256','UTF-8 e ausência de U+2014 nos arquivos enumerados'],
    integridade_fontes=integrity,arquivos_conferidos=scanned,links_locais_conferidos=linkcount,
    limite='Correspondência estrutural e aplicação, sem validação filológica ou aprovação de nomes; sem inspeção visual final do HTML ou teste de celular.')
dump(REV/'verificacao-final.json',result)
print(json.dumps({k:result[k] for k in ['registros','notas','marcas','registros_com_duvida','aplicadas_reconstituidas','falhas']},ensure_ascii=True))

"""Conferência de forma do Evangelho de Tomé, 20 páginas. Rodar da raiz do projeto.
Compara dados, Markdown, análise, HTML de estudo e fonte; grava relatorio-forma.txt."""
import csv,html,json,re,unicodedata as U
from pathlib import Path
T=Path('05-traducao/nag-hammadi/01-evangelho-de-tome'); W=T/'_trabalho'; R=Path('.')
rd=lambda f:Path(f).read_text(encoding='utf-8')
D={p:json.loads(rd(W/f'tome-{p}-dados.json')) for p in range(32,52)}
src={}
for r in csv.DictReader(open(W/'fonte/linhas.tsv',encoding='utf-8'),delimiter='\t'): src[int(r['pagina']),r['linha']]=r
err=[]; info=[]
def e(*a): err.append(' '.join(map(str,a)))
E=html.unescape(rd(T/'tome-leitura.html')); EL=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',E))
RP=rd('REVISAO-PENDENTE.md'); DEC=rd('DECISOES.md'); LIC=rd('LICOES.md'); PROG=rd('PROGRESSO.md')
ids=[n['id'] for d in D.values() for n in d['notas']]
nl={(p,l['numero']):l for p,d in D.items() for l in d['linhas']}
if set(nl)!=set(src): e('linhas a mais ou a menos',set(nl)^set(src))
if len(ids)!=len(set(ids)): e('nota repetida')
dit=[]; duv=[]; aberto=0
def refs(txt,onde):
    for p,l in re.findall(r'(?<![\d,.])(3[2-9]|4\d|5[01]),(\d{1,2})(?!\d)',txt):
        if (int(p),l) not in nl: e(onde,'remissão a linha que não existe',p+','+l)
    for r in re.findall(r'T\d\d-N\d\d',txt):
        if r not in ids: e(onde,'remissão a nota que não existe',r)
    for f in re.findall(r'\bF(\d+)\b',txt):
        if not re.search(rf'(^|\W)F{f}\b',DEC): e(onde,'decisão que não existe F'+f)
    for f in re.findall(r'\bL(\d{3})\b',txt):
        if f'### L{f}' not in LIC: e(onde,'lição que não existe L'+f)
for p,d in D.items():
    md=rd(T/f'tome-{p}.md'); an=rd(W/f'tome-{p}-analise.md'); cf=rd(W/f'tome-{p}-conferencia.md')
    for nome,t in(('md',md),('analise',an),('ficha',cf),('dados',rd(W/f'tome-{p}-dados.json'))):
        if '\u2014' in t: e(p,nome,'travessão longo')
        if '\ufffd' in t: e(p,nome,'caractere perdido')
        refs(t,f'{p} {nome}')
    info.append(f"{p}: {len(d['linhas'])} linhas, {len(d['notas'])} notas, {len(d['diferencas_layton'])} diferenças; {d['data']}; {d['estado']}")
    ord_=[int(l['numero']) for l in d['linhas']]
    if ord_!=list(range(ord_[0],ord_[0]+len(ord_))): e(p,'ordem das linhas')
    for l in d['linhas']:
        k=f"{p},{l['numero']}"; pt=l['portugues']; co=l['original']
        s=src[p,l['numero']]['texto']
        if co!=s and not any(re.search(rf'(?<!\d)({k}|{p},{int(l["numero"])-1}-{l["numero"]})(?!\d)',x) for x in d['diferencas_layton']): e(k,'troca sem registro nas diferenças')
        if co!=s: info.append(f'{k}: copta trocado | fonte {s} | mostrado {co}')
        if f'**{k}**\n\n{co}\n\n{pt}' not in md: e(k,'Markdown diferente dos dados')
        if co not in an or f'Português: {pt}' not in an: e(k,'análise diferente dos dados')
        if re.sub(r'\s+',' ',pt) not in EL or co not in EL: e(k,'HTML diferente dos dados')
        if not l['analise'].strip(): e(k,'sem análise')
        m=re.findall(r'\((\d+)\)',pt); dit+=m
        if m!=[x for x in l.get('ditos',[]) if x.isdigit()]: e(k,'dito no texto e no campo',m,l.get('ditos'))
        for c in pt:
            aberto+={'[':1,']':-1}.get(c,0)
            if aberto not in(0,1): e(k,'colchete')
        if re.search(r'  |^ | $| [,.;:!?]|\(\)|,,|\.\.(?!\.)',re.sub(r'(^| )\[\.\.\.\]','',pt)): e(k,'espaço ou ponto',pt)
        if re.search(r'\w-$',pt): e(k,'palavra partida no fim',pt)
        if '[?]' in pt:
            duv.append(k)
            if f'tome-{p}-{l["numero"]}' not in RP and k not in RP: e(k,'[?] fora de REVISAO-PENDENTE')
    if aberto: e(p,'colchete aberto no fim da página')
    for n in d['notas']:
        if re.search(r'Walber pode|para o ajuste|a decidir|para Walber',n['texto']): e(n['id'],'pergunta já respondida na nota')
        if n['texto'] not in md: e(n['id'],'nota diferente no Markdown')
        if re.sub(r'\s+',' ',n['texto']) not in EL: e(n['id'],'nota fora do HTML')
        a=re.findall(r'\d+,\d+',n['linhas'])
        if not a or str(p) not in [x.split(',')[0] for x in a]: e(n['id'],'linhas',n['linhas'])
if dit!=[str(i) for i in range(1,115)]: e('ditos fora de ordem',dit)
# termo novo da página precisa de linha no glossário (artigo inicial tolerado)
def cop(t): return re.sub(r'[^\u2c80-\u2cff\u03e2-\u03ef |]','',U.normalize('NFD',t))
GL=' '.join(cop(l.split('|')[1]) for s in re.split(r'(?=\n## )',rd('GLOSSARIO.md')) if 'Evangelho de Tomé' in s[:120] for l in s.split('\n') if l.count('|')>5)
for p,d in D.items():
    for t in d['termos_novos']:
        for w in cop(t).split():
            if len(w)>1 and w not in GL and w[1:] not in GL and w!='ⲛⲛϩⲓⲟⲙⲉ': e(p,'termo novo sem linha no glossário',t)
# frase nova em maiúscula depois de linha sem pontuação, também entre páginas
nomes='Iesous|Didymos|Ioudas|Thomas|Iakobos|Simon|Petros|Matthaios|Mariham|Iohannes|Adam|Israel|Salome|Ioudaia|Kaisar|Pai|Filho|Espírito|Todo|Batista|Deus'
ks=sorted(nl,key=lambda k:(k[0],int(k[1])))
for a,b in zip(ks,ks[1:]):
    x,y=nl[a]['portugues'],re.sub(r'^\(\d+\) ','',nl[b]['portugues'])
    if re.match(r'[A-ZÁÉÍÓÚÂÊÔÃÕ]',y) and not re.match(nomes,y) and not re.search(r'[.:?!\]]$',x): e('%d,%s'%b,'maiúscula sem ponto antes',x,'/',y)
alvo=re.findall(r'^\|\s*(?:<a[^>]*></a>)?\s*(tome-\d\d-\d+)',RP,re.M)
info+=[f'linhas {len(nl)}; notas {len(ids)}; ditos {len(dit)}; [?] no texto: {", ".join(duv)}']
for r in csv.DictReader(open('ferramentas/leitura-fluida/nomes/tome.tsv',encoding='utf-8'),delimiter='\t'):
    q=[k for k,l in nl.items() if re.search(rf"\b{r['forma']}\b",l['portugues'])]
    if not q: e('nome da tabela que não está no texto',r['forma'])
    else: info.append(f"nome {r['forma']}: {len(q)} linhas, primeira {q[0][0]},{q[0][1]}")
Path(W/'conferencia-final/relatorio-forma.txt').write_text('ERROS: %d\n'%len(err)+'\n'.join(err)+'\n\nDADOS\n'+'\n'.join(info)+'\n',encoding='utf-8')
print(len(err),'erros')

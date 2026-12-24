"""Extrai do TEI de Dilley (Coptic Scriptorium) o Evangelho de Tomé linha a linha.

Saídas em _trabalho/fonte/:
  linhas.tsv   pagina, linha_codice, linha_arquivo, ditos que começam na linha, texto (grupos ligados separados por espaço)
  palavras.tsv pagina, linha_codice (17-18 quando a palavra atravessa a quebra), dito, parte, grupo, forma, lema, classe, lingua
Na página 32 o arquivo numera as linhas de 1 a 18; no códice o tratado começa na linha 10 (imagem Brill, PDF 57).
"""
import sys, os, xml.etree.ElementTree as ET
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
FONTE = os.path.join(RAIZ, '01-fontes', 'copta-nag-hammadi', 'coptic-scriptorium-tome', 'thomas_gospel.xml')
SAIDA = os.path.join(AQUI, 'fonte')
os.makedirs(SAIDA, exist_ok=True)
T = '{http://www.tei-c.org/ns/1.0}'
DESLOC = {'32': 9}

body = ET.parse(FONTE).getroot().find(f'{T}text/{T}body')
estado = {'pag': None, 'lin': None, 'dito': None, 'parte': None, 'grupo': 0}
linhas = {}      # (pag, lin) -> lista de pedaços por grupo
inicio = {}      # (pag, lin) -> ditos que começam
palavras = []
dito_pendente = []

def chave():
    return (estado['pag'], estado['lin'])

def pedaco(txt):
    txt = ''.join((txt or '').split())   # o XML às vezes quebra a linha dentro da palavra
    if not txt or estado['lin'] is None:
        return
    linhas.setdefault(chave(), []).append((estado['grupo'], txt))

def anda(el, w=None):
    tag = el.tag.replace(T, '')
    if tag == 'pb':
        estado['pag'] = el.get('{http://www.w3.org/XML/1998/namespace}id').split('.')[1]
    elif tag == 'lb':
        estado['lin'] = int(el.get('n')) + DESLOC.get(estado['pag'], 0)
    elif tag == 'div1':
        estado['dito'] = el.get('n')
        dito_pendente.append(el.get('n'))
    elif tag == 'p':
        estado['parte'] = el.get('n')
    elif tag == 'phr':
        estado['grupo'] += 1
    if tag == 'w':
        w = {'pag': estado['pag'], 'lin': estado['lin'], 'dito': estado['dito'], 'parte': estado['parte'],
             'grupo': estado['grupo'], 'forma': '', 'lema': el.get('lemma', ''), 'classe': el.get('type', ''),
             'lingua': el.get('{http://www.w3.org/XML/1998/namespace}lang', '')}
        palavras.append(w)
    if dito_pendente and w is not None and estado['lin'] is not None:
        inicio.setdefault(chave(), []).extend(dito_pendente); dito_pendente.clear()
    if w is not None and el.text and el.text.strip():
        pedaco(el.text); w['forma'] += ''.join(el.text.split()); w['fim'] = estado['lin']
    for filho in el:
        anda(filho, w)
        if w is not None and filho.tail and filho.tail.strip():
            pedaco(filho.tail); w['forma'] += ''.join(filho.tail.split()); w['fim'] = estado['lin']

anda(body)

with open(os.path.join(SAIDA, 'linhas.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('pagina\tlinha\tlinha_arquivo\tditos\ttexto\n')
    for (pag, lin), pecas in sorted(linhas.items(), key=lambda k: (int(k[0][0]), k[0][1])):
        partes, ult = [], None
        for g, t in pecas:
            if g == ult: partes[-1] += t
            else: partes.append(t)
            ult = g
        f.write(f"{pag}\t{lin}\t{lin - DESLOC.get(pag, 0)}\t{','.join(inicio.get((pag, lin), []))}\t{' '.join(partes)}\n")
with open(os.path.join(SAIDA, 'palavras.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('pagina\tlinha\tdito\tparte\tgrupo\tforma\tlema\tclasse\tlingua\n')
    for w in palavras:
        if w.get('fim') not in (None, w['lin']):
            w['lin'] = f"{w['lin']}-{w['fim']}"
        f.write('\t'.join(str(w[k]) for k in ('pag', 'lin', 'dito', 'parte', 'grupo', 'forma', 'lema', 'classe', 'lingua')) + '\n')
print('linhas', len(linhas), 'palavras', len(palavras), 'ditos', len(set(w['dito'] for w in palavras)))

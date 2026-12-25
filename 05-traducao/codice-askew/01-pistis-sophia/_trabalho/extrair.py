# Extrai do TEI do Coptic Scriptorium (01-fontes, somente leitura) o arquivo de trabalho de um capitulo.
# Uso: python -I extrair.py CAP   -> fonte/cap-NNN.tsv (uma palavra por linha), fonte/cap-NNN.txt (uma frase por linha)
#                                    fonte/cap-NNN-ingles-da-fonte.txt (ingles antigo embutido; so para achar omissao, F15)
import sys, re, glob, os
AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = os.path.join(AQUI, '..', '..', '..', '..', '01-fontes', 'copta-outros', 'coptic-scriptorium-pistis-sophia')
cap = sys.argv[1]

def ordem(f):
    m = re.search(r'book_(\d)_part(\d)', f)
    return (int(m.group(1)), int(m.group(2))) if m else (9, 9)

frases = []  # (aq, ingles, [grupos]) ; grupo = [(forma, lema, classe, lingua)]
aq = ''
for f in sorted(glob.glob(os.path.join(FONTE, '*.xml')), key=ordem):
    t = open(f, encoding='utf-8').read()
    # a marca pb pode vir antes do div1: guardar a ultima vista
    pos = 0
    for m in re.finditer(r'<div1 n="([^"]+)">(.*?)</div1>', t, re.S):
        antes = re.findall(r'<pb xml:id="(\w+)"/>', t[pos:m.start()])
        if antes: aq = antes[-1]
        pos = m.end()
        if m.group(1) != cap:
            dentro = re.findall(r'<pb xml:id="(\w+)"/>', m.group(2))
            if dentro: aq = dentro[-1]
            continue
        corpo = m.group(2)
        for parte in re.split(r'(<pb xml:id="\w+"/>|<s [^>]*>.*?</s>|<s>.*?</s>)', corpo, flags=re.S):
            pb = re.match(r'<pb xml:id="(\w+)"/>', parte)
            if pb:
                aq = pb.group(1); continue
            s = re.match(r'<s(?: style="([^"]*)")?[^>]*>(.*)</s>', parte, re.S)
            if not s: continue
            grupos = []
            aq_frase = aq
            for g in re.split(r'</phr>', s.group(2)):
                pbi = re.findall(r'<pb xml:id="(\w+)"/>', g)
                if pbi:
                    aq = pbi[-1]
                    grupos.append([('{%s}' % aq, '', 'QUEBRA', '')])
                ws = []
                for w in re.finditer(r'<w ([^>]*)>(.*?)</w>', g, re.S):
                    at = dict(re.findall(r'([\w:]+)="([^"]*)"', w.group(1)))
                    forma = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', w.group(2)))
                    ws.append((forma, at.get('lemma', ''), at.get('type', ''), at.get('xml:lang', '')))
                if ws: grupos.append(ws)
            frases.append((aq_frase, s.group(1) or '', grupos))

assert frases, 'capitulo nao encontrado: ' + cap
num = '%03d' % int(cap) if cap.isdigit() else cap
out = os.path.join(AQUI, 'fonte')
with open(os.path.join(out, 'cap-%s.tsv' % num), 'w', encoding='utf-8', newline='\n') as h:
    h.write('frase\tgrupo\tforma\tlema\tclasse\tlingua\n')
    for i, (a, ing, grupos) in enumerate(frases, 1):
        for j, g in enumerate(grupos, 1):
            for forma, lema, cl, lg in g:
                h.write('%d\t%d\t%s\t%s\t%s\t%s\n' % (i, j, forma, lema, cl, lg))
with open(os.path.join(out, 'cap-%s.txt' % num), 'w', encoding='utf-8', newline='\n') as h:
    for i, (a, ing, grupos) in enumerate(frases, 1):
        h.write('%s.%d\t%s\t%s\n' % (cap, i, a, ' '.join(''.join(w[0] for w in g) for g in grupos)))
with open(os.path.join(out, 'cap-%s-ingles-da-fonte.txt' % num), 'w', encoding='utf-8', newline='\n') as h:
    for i, (a, ing, grupos) in enumerate(frases, 1):
        h.write('%s.%d\t%s\n' % (cap, i, ing))
print(cap, len(frases), 'frases', sum(len(g) for _, _, gs in frases for g in gs if g[0][2] != 'QUEBRA'), 'palavras')

# Renderiza paginas de um dicionario de 03-dicionarios para leitura em imagem.
# Uso: python dic.py azevedo|abbott PDFPAG [PDFPAG ...]   -> img/dic-<nome>-pNNN.png
#      python dic.py azevedo cab INI FIM                  -> img/dic-azevedo-cab-INI-FIM.png (cabecalhos das paginas, para achar o verbete)
import sys, glob
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf, os
AQUI = os.path.dirname(os.path.abspath(__file__))
D = r"C:/Claude/Projetos/Escrituras/03-dicionarios"
nome = sys.argv[1]
pad = {'azevedo': '*Azevedo*', 'abbott': '*bbott*'}[nome]
arq = glob.glob(os.path.join(D, pad))[0]
d = pymupdf.open(arq)
if sys.argv[2] == 'cab':
    ini, fim = int(sys.argv[3]), int(sys.argv[4])
    frac = float(sys.argv[5]) if len(sys.argv) > 5 else 0.09
    tiras = []
    for p in range(ini, fim + 1):
        pg = d[p - 1]; r = pg.rect
        tiras.append((p, pg.get_pixmap(dpi=70, clip=pymupdf.Rect(r.x0, r.y0, r.x1, r.y0 + r.height * frac))))
    w = max(t[1].width for t in tiras); h = max(t[1].height for t in tiras)
    cols = 3
    lin = (len(tiras) + cols - 1) // cols
    out = pymupdf.open(); page = out.new_page(width=w * cols, height=(h + 14) * lin)
    for i, (p, pm) in enumerate(tiras):
        x = (i % cols) * w; y = (i // cols) * (h + 14)
        page.insert_image(pymupdf.Rect(x, y + 14, x + pm.width, y + 14 + pm.height), pixmap=pm)
        page.insert_text((x + 4, y + 11), 'PDF %d' % p, fontsize=10, color=(1, 0, 0))
    page.get_pixmap(dpi=72).save(os.path.join(AQUI, 'img', 'dic-%s-cab-%d-%d.png' % (nome, ini, fim)))
    print(d.page_count, 'paginas;', len(tiras), 'cabecalhos')
else:
    for p in sys.argv[2:]:
        d[int(p) - 1].get_pixmap(dpi=120).save(os.path.join(AQUI, 'img', 'dic-%s-p%03d.png' % (nome, int(p))))
    print(d.page_count, 'paginas; rect', d[int(sys.argv[2]) - 1].rect)

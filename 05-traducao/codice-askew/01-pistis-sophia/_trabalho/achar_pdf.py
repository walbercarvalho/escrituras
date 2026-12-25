# Procura palavras na camada de texto das paginas iniciais da Brill (so latim; o copta nao sai).
# Uso: python -I achar_pdf.py INI FIM palavra [palavra ...]
import sys
sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps")
import pymupdf
d = pymupdf.open(r"C:/Claude/Projetos/Escrituras/01-fontes/copta-outros/Pistis Sophia.pdf")
for i in range(int(sys.argv[1]) - 1, int(sys.argv[2])):
    t = d[i].get_text()
    for w in sys.argv[3:]:
        for linha in t.split("\n"):
            if w.lower() in linha.lower():
                print(i + 1, "|", linha.encode("ascii", "replace").decode()[:160])

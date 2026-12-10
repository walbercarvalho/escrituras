# Sequência de números de versículo e de capítulo lidos na camada OCR de Charles 1906.
# Indicativo: serve para achar as páginas e as divergências, que são conferidas na imagem.
import os, re, json
AQUI = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(AQUI, "..", "charles-ocr.json"), encoding="utf-8"))
GE = r"[ሀ-፿]"
ROM = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}

def romano(s):
    s = s.replace("1", "I").replace("l", "I")
    if not s or any(ch not in ROM for ch in s):
        return None
    t = 0
    for i, ch in enumerate(s):
        v = ROM[ch]
        t += -v if i + 1 < len(s) and ROM[s[i + 1]] > v else v
    return t

def eventos():
    ev = []
    for p in C:
        for y, x, sz, t in p["linhas"]:
            for m in re.finditer(r"(?:(?<=\s)|^)([0-9IVXLCl]{1,9})\.\s*[“”\"'*]*(?=%s)" % GE, t):
                tok = m.group(1)
                if tok.isdigit():
                    ev.append((p["pdf"], y, x, "v", int(tok)))
                else:
                    r = romano(tok)
                    if r:
                        ev.append((p["pdf"], y, x, "c", r))
    return ev

if __name__ == "__main__":
    ev = eventos()
    json.dump(ev, open(os.path.join(AQUI, "..", "charles-eventos.json"), "w", encoding="utf-8"))
    print(len(ev))

# Confere fonte/henoch-NNN.txt contra o TXT de HaCohen: juntando os versículos de cada capítulo
# deve sair o mesmo texto, letra por letra e sinal por sinal, depois das trocas registradas em
# scripts/trocas.py (só o espaço em branco é normalizado: quebras de linha e espaços repetidos
# viram um espaço). Confere também a numeração 1..N e conta as letras que mudaram.
# Uso: python -I verificar.py -> relatório em verificacao.txt
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hacohen, trocas

FONTE = os.path.join(AQUI, "..", "fonte")
rel, erros, total, n_trocas = [], 0, 0, 0
for cap in range(1, 109):
    linhas = open(os.path.join(FONTE, "henoch-%03d.txt" % cap), encoding="utf-8").read().split("\n")
    assert linhas[-1] == "", cap
    pares = [l.split("\t") for l in linhas[:-1]]
    nums = [int(n) for n, _ in pares]
    junto = " ".join(x for _, x in pares)
    t = hacohen.texto(cap)
    ts = trocas.trocas(cap, t)
    orig = " ".join(trocas.aplicar(t, ts)[0].split())
    n_trocas += len(ts)
    ok_num = nums == list(range(1, len(nums) + 1))
    ok_txt = junto == orig
    vazio = [n for n, x in pares if not x.strip()]
    if not (ok_num and ok_txt) or vazio:
        erros += 1
        i = next((k for k, (a, b) in enumerate(zip(junto, orig)) if a != b), min(len(junto), len(orig)))
        rel.append("cap %d: numeração %s, texto %s, primeira diferença no caractere %d, vazios %s"
                   % (cap, "ok" if ok_num else "ERRO", "ok" if ok_txt else "ERRO", i, vazio))
    total += len(pares)
rel.append("capítulos: 108; versículos: %d; trocas de letra aplicadas: %d; capítulos com erro: %d" % (total, n_trocas, erros))
open(os.path.join(AQUI, "..", "verificacao.txt"), "w", encoding="utf-8").write("\n".join(rel) + "\n")
print("versiculos", total, "trocas", n_trocas, "erros", erros)

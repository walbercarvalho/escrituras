import json, sys
for c in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    d = json.load(open(f'../jubileus-{c:02d}-dados.json', encoding='utf-8'))['registros']
    print(c, len(d), sum(r['portugues'].count('[?]') for r in d))

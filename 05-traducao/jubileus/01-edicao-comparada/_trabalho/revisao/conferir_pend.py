import json
for c in range(6, 16):
    d = json.load(open(f'jubileus-{c:02d}-dados.json', encoding='utf-8'))['registros']
    p = json.load(open(f'jubileus-{c:02d}-pendencias.json', encoding='utf-8'))
    com = {r['unidade']: r['portugues'].count('[?]') for r in d if '[?]' in r['portugues']}
    pu = [q['unidade'] for q in p]
    print(c, 'marcas', sum(com.values()), 'em', len(com), '| pendencias', len(pu),
          '| sem marca:', [u for u in pu if u not in com], '| sem pendencia:', [u for u in com if u not in pu])

import json, collections
ap = json.load(open('aplicadas.json', encoding='utf-8'))
c = collections.Counter((a['cap'], a['campo']) for a in ap)
t = collections.Counter(a['tipo'] for a in ap)
u = collections.Counter(a['cap'] for a in ap if a['campo'] == 'portugues')
un = {(a['cap'], a['unidade']) for a in ap if a['campo'] == 'portugues'}
print(sorted(c.items())); print(t.most_common()); print('versiculos com texto mudado', len(un), collections.Counter(k for k, _ in un))
tot = sum(len(json.load(open(f'propostas-{k}.json', encoding='utf-8'))) for k in ('01','02','03','04','05'))
print('propostas', tot)

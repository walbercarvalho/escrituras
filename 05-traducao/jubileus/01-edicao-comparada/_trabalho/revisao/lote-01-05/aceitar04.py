import json
a = json.load(open('aceitas.json', encoding='utf-8'))
a['04'] = [i for i in range(65) if i not in (2, 5, 9, 17, 20, 23, 26, 48, 58, 62)]
a['recusadas'].append({'cap': '04', 'indice': 26, 'motivo': 'segundo as ordenações de cada um de seus meses já dá a posse; a troca deixava a frase truncada.'})
open('aceitas.json', 'w', encoding='utf-8').write(json.dumps(a, ensure_ascii=False, indent=2) + '\n')
print(len(a['04']))

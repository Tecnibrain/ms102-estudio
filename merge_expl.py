# -*- coding: utf-8 -*-
"""Fusiona data/explicaciones.json en preguntas.json y regenera preguntas.js."""
import json

P = 'data/preguntas.json'
q = json.load(open(P, encoding='utf-8'))
def load(path):
    try:
        return json.load(open(path, encoding='utf-8'))
    except FileNotFoundError:
        return {}

expl = load('data/explicaciones.json')
inter = load('data/interactivas.json')
trad = load('data/traducciones.json')   # ingles -> espanol (solo lo no tecnico)


def tr(t):
    return trad.get(t, t)


def traducir(it):
    """Aplica el diccionario a afirmaciones, etiquetas y opciones."""
    it = json.loads(json.dumps(it))      # copia, no tocar el origen
    for s in it.get('statements', []):
        s['t'] = tr(s['t'])
    for bl in it.get('blanks', []):
        if bl.get('label'):
            bl['label'] = tr(bl['label'])
        bl['options'] = [tr(o) for o in bl['options']]
    if it.get('options'):
        it['options'] = [tr(o) for o in it['options']]
    if it.get('pool'):
        it['pool'] = tr(it['pool'])
    return it

n = m = 0
for e in q:
    t = expl.get(str(e['id']))
    if t:
        e['explicacion'] = t; n += 1
    it = inter.get(str(e['id']))
    if it:
        e['inter'] = traducir(it); m += 1
    else:
        e.pop('inter', None)      # retirada del archivo -> quitarla del banco

json.dump(q, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open('data/preguntas.js', 'w', encoding='utf-8').write(
    'window.MS102_DATA=' + json.dumps(q, ensure_ascii=False) + ';')
print(f'explicaciones: {n} | interactivas: {m} / {len(q)} preguntas')

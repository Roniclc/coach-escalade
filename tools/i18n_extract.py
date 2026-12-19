#!/usr/bin/env python3
"""Liste les textes de l'appli à traduire.

Usage :
  python3 tools/i18n_extract.py            -> écrit lang/_textes.json (tous les textes candidats, pour relecture)
  python3 tools/i18n_extract.py en         -> crée ou complète lang/en.json : ajoute les textes manquants avec ""
                                             (une traduction vide = le texte français reste affiché)

Les textes viennent de trois endroits d'index.html :
  1. les appels t('…') (textes avec une partie variable {x}) ;
  2. le texte du HTML fixe ;
  3. les chaînes JavaScript qui ressemblent à du texte d'interface.
Le 3e point ramène aussi des faux positifs (valeurs du Sheet, clés) : sans danger, une clé inutile ne traduit rien.
Les textes construits par concaténation ('Envoyé le '+d) ne sont pas traduisibles tant qu'ils ne passent pas par t().
Ajouter une langue : remplir lang/<code>.json, puis ajouter <code>:'Nom' dans LANGS (index.html).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
script = src[src.rindex('<script'):]
html = src[:src.rindex('<script')]
html = re.sub(r'<style.*?</style>', '', html, flags=re.S)

keys = set()
# 1. t('…')
for m in re.finditer(r"""\bt\(\s*(['"])((?:\\.|(?!\1).)*)\1""", script):
    keys.add(m.group(2).replace("\\'", "'"))
# 2. HTML fixe
for m in re.finditer(r'>([^<>]+)<', html):
    t = m.group(1).strip()
    if re.search(r'[A-Za-zÀ-ÿ]{2}', t):
        keys.add(t)
for m in re.finditer(r'(?:placeholder|aria-label|title)="([^"]+)"', src):
    keys.add(m.group(1).strip())
# 3. chaînes JS d'interface
skip = re.compile(r'^(coach:|https?:|#|\.|[a-z-]+:|[a-z0-9_-]+$|[A-Z_]+$|<|\d)')
for m in re.finditer(r"'((?:\\'|[^'\n])*)'", script):
    t = m.group(1).replace("\\'", "'")
    for part in re.split(r'<[^>]+>', t):
        p = part.strip(' ·:').strip()
        if len(p) < 2 or skip.match(p) or not re.search(r'[A-Za-zÀ-ÿ]', p) or re.search(r'["=\\]|^\w+\(', p):
            continue
        if ' ' in p or re.search(r'[À-ÿ]', p) or p[:1].isupper():
            keys.add(p)

keys = sorted(k for k in keys if k)
os.makedirs(os.path.join(ROOT, 'lang'), exist_ok=True)
if len(sys.argv) > 1:
    path = os.path.join(ROOT, 'lang', sys.argv[1] + '.json')
    old = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    new = {k: old.get(k, '') for k in keys}
    new.update({k: v for k, v in old.items() if k not in new})  # garde les traductions des textes retirés
    json.dump(new, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(f'{path} : {len(new)} textes, {sum(1 for v in new.values() if not v)} à traduire')
else:
    path = os.path.join(ROOT, 'lang', '_textes.json')
    json.dump(keys, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{path} : {len(keys)} textes candidats')

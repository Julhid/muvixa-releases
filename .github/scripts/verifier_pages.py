#!/usr/bin/env python3
"""Vérifie que les pages publiques n'ont pas été vidées ni abîmées. Aucun fichier n'est écrit ici.
   python3 .github/scripts/verifier_pages.py [dossier]"""
import json, os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else '.'
PAGES = {'README.md': (20000, ['## Téléchargement', '## Installation', '## Confidentialité', '## Soutenir le projet', 'ko-fi.com/muvixa']),
         'README.en.md': (18000, ['## Download', '## Installation', '## Privacy', '## Support the project', 'ko-fi.com/muvixa']),
         'CHANGELOG.md': (2000, []), 'CHANGELOG.en.md': (2000, [])}
def controler(r):
    e = []
    lire = lambda f: open(os.path.join(r, f), encoding='utf-8').read() if os.path.exists(os.path.join(r, f)) else ''
    for f, (mini, titres) in PAGES.items():
        t = lire(f)
        if len(t.encode()) < mini: e.append(f'{f} : {len(t.encode())} octets, au moins {mini} attendus (fichier vidé ou coupé ?)')
        else: e += [f'{f} : « {x} » a disparu' for x in titres if x not in t]
        for lien in set(re.findall(r'(?:src|href)="(docs/[^"#]+)"', t)):
            if not os.path.exists(os.path.join(r, lien)): e.append(f'{f} : image ou fichier absent, {lien}')
    for f in ('latest.json', 'latest-test.json'):
        try:
            j = json.loads(lire(f)); assert j['versionName'] and j['versionCode'] and all(re.fullmatch(r'[0-9a-f]{64}', x) for x in j['sha256'].values())
        except Exception as x: e.append(f'{f} : illisible ou incomplet ({type(x).__name__})')
    try:
        v = json.loads(lire('latest.json')); t = lire('README.md')
        if t and v['versionName'] not in t: e.append(f"README.md n'annonce pas la version stable {v['versionName']}")
        if 'Test' in v['versionName']: e.append('latest.json annonce une version Test comme version stable')
    except Exception: pass
    return e
if __name__ == '__main__':
    e = controler(R); [print('::error::' + x) for x in e]; print('Pages publiques :', 'à corriger' if e else 'complètes'); sys.exit(bool(e))

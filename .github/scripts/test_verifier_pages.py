"""python3 -m unittest .github/scripts/test_verifier_pages.py : le contrôle doit réagir aux pannes déjà vues."""
import os, shutil, sys, tempfile, unittest
I = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, I); R = os.path.join(I, '..', '..')
from verifier_pages import controler
class T(unittest.TestCase):
    def setUp(s):
        s.d = tempfile.mkdtemp()
        for f in ('README.md', 'README.en.md', 'CHANGELOG.md', 'CHANGELOG.en.md', 'latest.json', 'latest-test.json'): shutil.copy(os.path.join(R, f), s.d)
        os.symlink(os.path.abspath(os.path.join(R, 'docs')), os.path.join(s.d, 'docs'))
    def tearDown(s): shutil.rmtree(s.d)
    def ecrire(s, f, t): open(os.path.join(s.d, f), 'w', encoding='utf-8').write(t)
    def test_pages_actuelles(s): s.assertEqual(controler(s.d), [])
    def test_readme_vide(s): s.ecrire('README.md', ''); s.assertTrue(any('README.md' in x for x in controler(s.d)))
    def test_readme_coupe(s): t = open(os.path.join(s.d, 'README.en.md'), encoding='utf-8').read(); s.ecrire('README.en.md', t[:9000]); s.assertTrue(controler(s.d))
    def test_manifeste_casse(s): s.ecrire('latest.json', '{'); s.assertTrue(controler(s.d))
if __name__ == '__main__': unittest.main()

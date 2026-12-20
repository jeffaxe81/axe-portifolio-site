import unittest
from pathlib import Path
import re
class LocalizedCatalogTests(unittest.TestCase):
    def test_catalogs(self):
        for name,lang in [('index.html','pt-BR'),('en.html','en-US'),('es.html','es')]:
            with self.subTest(name=name):
                html=Path(name).read_text(encoding='utf-8')
                self.assertIn(f'<html lang="{lang}">',html)
                self.assertEqual(len(set(re.findall(r'data-mark="([^"]+)"',html))),16)
                self.assertNotRegex(html,r'<script[^>]+src="https?:')
                for link in re.findall(r'href="(solucoes/[^"]+)"',html):
                    self.assertTrue(Path(link).is_file())
    def test_headers(self):
        headers=Path('_headers').read_text()
        for key in ['Content-Security-Policy','Permissions-Policy','Strict-Transport-Security']:
            self.assertIn(key,headers)
if __name__=='__main__':
    unittest.main()

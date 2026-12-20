import unittest
from pathlib import Path
import re
class DetailTranslations(unittest.TestCase):
    def test_catalog_links(self):
        for lang,suffix in [('en','-en.html'),('es','-es.html')]:
            html=Path(lang+'.html').read_text(encoding='utf-8')
            links=re.findall(r'href="(solucoes/[^"]+)"',html)
            self.assertEqual(len(set(links)),16)
            self.assertTrue(all(p.endswith(suffix) for p in links))
            for p in links:
                self.assertTrue(Path(p).is_file(),p)
            self.assertIn('src="app.js"',html)
            self.assertIn('id="search"',html)
    def test_sitemap(self):
        import xml.etree.ElementTree as ET
        root=ET.parse('sitemap.xml').getroot()
        urls=[e.text for e in root.iter() if e.tag.endswith('}loc')]
        self.assertEqual(len(urls),51)
        self.assertEqual(len(set(urls)),51)
    def test_counter(self):
        js=Path('app.js').read_text(encoding='utf-8')
        for phrase in ['solutions found','soluciones encontradas','soluções encontradas']:
            self.assertIn(phrase,js)
if __name__=='__main__':
    unittest.main()

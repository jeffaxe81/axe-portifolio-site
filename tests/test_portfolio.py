import unittest
from pathlib import Path
from html.parser import HTMLParser
class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.html=Path('index.html').read_text(encoding='utf-8')
    def test_catalog(self):
        self.assertEqual(self.html.count('class="project"'),16)
    def test_accessibility(self):
        for value in ['lang="pt-BR"','role="status"','for="search"','class="skip"']:
            self.assertIn(value,self.html)
    def test_assets(self):
        for name in ['style.css','app.js','_headers']:
            self.assertTrue(Path(name).is_file())
    def test_seo(self):
        for value in ['name="description"','property="og:title"','<title>']:
            self.assertIn(value,self.html)
if __name__=='__main__':
    unittest.main()

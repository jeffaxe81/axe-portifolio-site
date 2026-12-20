import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
class CanonicalTests(unittest.TestCase):
    def test_detail_headers(self):
        headers=Path('_headers').read_text()
        urls=[e.text for e in ET.parse('sitemap.xml').getroot().iter() if e.tag.endswith('}loc') and '/solucoes/' in e.text]
        self.assertEqual(len(set(urls)),48)
        for url in urls:
            route=url.split('axesistemas.com.br',1)[1]
            self.assertTrue(Path(route.lstrip('/')+'.html').is_file())
            self.assertIn(route+'\n  Link: <'+url+'>; rel="canonical"',headers)

import json,pathlib,unittest
class Showcase(unittest.TestCase):
 def test_projects(self):
  p=json.loads(pathlib.Path('site/projects.json').read_text());self.assertEqual(len(p),10);self.assertEqual(len({x['slug'] for x in p}),10)
  for x in p:
   self.assertTrue(x['evidence'].startswith(x['source']+'/actions/runs/'));self.assertIn(x['name'],pathlib.Path('docs/project-showcase.md').read_text())
 def test_pages(self):
  for name in ['showcase','brochure']:
   s=pathlib.Path('site/'+name+'.html').read_text();self.assertEqual(s.count('<article '),10)
if __name__=='__main__':unittest.main()

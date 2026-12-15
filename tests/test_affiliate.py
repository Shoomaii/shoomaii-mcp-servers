import tempfile
import unittest
from pathlib import Path

from scripts.apply_apify_affiliate import process_roots


class AffiliateTest(unittest.TestCase):
    def test_destinations_and_idempotence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / 'links.md'
            base = 'https://apify.com/shoomaii'
            deep = base + '/company-dossier/input-schema?tab=example&empty='
            original = f'[input]({deep}#fields) <{base}> {base}/actor?fpr=old. {base}-other/actor'
            path.write_text(original)
            self.assertEqual(process_roots([root], 'demo', True), (1, 3))
            self.assertEqual(path.read_text(), original)
            self.assertEqual(process_roots([root], 'demo', False), (1, 3))
            self.assertEqual(path.read_text(),
                             f'[input]({deep}&fpr=demo#fields) <{base}?fpr=demo> {base}/actor?fpr=demo. {base}-other/actor')
            self.assertEqual(process_roots([root], 'demo', False), (0, 0))


class ConfigurationTest(unittest.TestCase):
    def test_http_endpoints_match_shared_config(self):
        import json
        root = Path(__file__).resolve().parents[1]
        shared = json.loads((root / 'mcp-servers.json').read_text())['mcpServers']
        for client, key in [('vscode', 'servers'), ('copilot', 'mcpServers')]:
            config = json.loads((root / f'{client}-mcp.json').read_text())
            self.assertEqual(set(shared), set(config[key]))
            if client == 'vscode':
                self.assertTrue(config['inputs'][0]['password'])
            for name, entry in config[key].items():
                self.assertEqual(entry['url'], shared[name]['url'])
                self.assertEqual(entry['type'], 'http')
                self.assertIn('${', entry['headers']['Authorization'])

"""Catalog discovery for static hosting and the local server."""
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from index_data import level_files, write_catalog
from serve import StudyHandler


class CatalogTest(unittest.TestCase):
    def test_add_remove_and_live_response(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            self.assertEqual(write_catalog(root), [])
            for name in ('N4.json', 'N5.json', 'N2.json', 'note.txt', 'bad name.json'):
                (root / 'data' / name).write_text('{}')
            self.assertEqual(write_catalog(root), ['N5.json', 'N4.json', 'N2.json'])
            self.assertEqual(json.loads((root / 'data-manifest.json').read_text()), level_files(root))
            handler = StudyHandler.__new__(StudyHandler)
            handler.path = '/data-manifest.json?refresh=1'
            handler.send_response = lambda status: self.assertEqual(status, 200)
            handler.send_header = lambda *args: None
            handler.end_headers = lambda: None
            with patch('serve.level_files', lambda: level_files(root)):
                handler.wfile = io.BytesIO()
                handler.do_GET()
                self.assertEqual(json.loads(handler.wfile.getvalue()), ['N5.json', 'N4.json', 'N2.json'])
                (root / 'data' / 'N4.json').unlink()
                (root / 'data' / 'N3.json').write_text('{}')
                handler.wfile = io.BytesIO()
                handler.do_GET()
                self.assertEqual(json.loads(handler.wfile.getvalue()), ['N5.json', 'N3.json', 'N2.json'])


if __name__ == '__main__':
    unittest.main()

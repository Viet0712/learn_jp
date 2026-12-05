"""Generate the level catalog for static hosting from data/*.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def level_files(root=ROOT):
    return sorted(
        (p.name for p in (root / 'data').glob('*.json')
         if p.is_file() and re.fullmatch(r'[A-Za-z0-9_-]+\.json', p.name)),
        key=lambda name: (0, -int(name[1:-5])) if re.fullmatch(r'N[1-5]\.json', name) else (1, name),
    )


def write_catalog(root=ROOT):
    files = level_files(root)
    (root / 'data-manifest.json').write_text(json.dumps(files, indent=2) + '\n', encoding='utf-8')
    return files


if __name__ == '__main__':
    print('Levels:', ', '.join(write_catalog()) or '(empty)')

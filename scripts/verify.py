"""Validate local links, screenshots, embedded builds and optional JS syntax."""
from pathlib import Path
from html.parser import HTMLParser
import re
import shutil
import subprocess
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v:
                self.urls.append(v)

def verify_link(base, value):
    p = urlsplit(value)
    if p.scheme or p.netloc or not p.path: return
    assert (base / unquote(p.path)).is_file(), f'Broken link: {base}: {value}'

for name in ('architect-academy', 'repo-quest', 'chronicle'):
    folder = root / 'games' / name
    for f in ('README.md', 'index.html', 'Play.html', 'game.js', 'curriculum.js', 'build.py'):
        assert (folder / f).is_file(), f'Missing {name}/{f}'
    bundle = (folder / 'Play.html').read_text()
    assert 'const COURSE' in bundle and 'data:image/jpeg;base64,' in bundle, name
    assert '<script src="game.js"' not in bundle and '<script src="curriculum.js"' not in bundle, name
    for f in folder.glob('*.js'):
        if shutil.which('node'): subprocess.run(['node', '--check', str(f)], check=True)
    print(f'PASS: {name} standalone bundle and source')
parser = Links(); parser.feed((root / 'index.html').read_text())
for url in parser.urls: verify_link(root, url)
for value in re.findall(r'\]\(([^)]+)\)', (root / 'README.md').read_text()):
    if ' ' not in value: verify_link(root, value)
for name in ('architect', 'repo-quest', 'chronicle', 'launcher'):
    assert (root / 'docs' / 'screenshots' / (name + '.png')).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), name
print('PASS: root links and four PNG screenshots')
if not shutil.which('node'): print('NOTE: Node.js unavailable; syntax validation skipped.')

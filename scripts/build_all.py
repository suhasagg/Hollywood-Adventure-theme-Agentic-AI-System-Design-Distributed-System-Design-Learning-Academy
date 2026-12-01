"""Rebuild the three offline bundles with Python's standard library."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
for name in ('architect-academy', 'repo-quest', 'chronicle'):
    game = root / 'games' / name
    subprocess.run([sys.executable, str(game / 'build.py')], cwd=game, check=True)
    print(f'Built {name}: {(game / "Play.html").stat().st_size:,} bytes')

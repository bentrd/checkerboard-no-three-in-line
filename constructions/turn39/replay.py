"""Regenerate the 74,047 profiles and test the possible quarter-turns."""
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from replay import compile_cpp

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    with tempfile.TemporaryDirectory() as work:
        profiles = subprocess.check_output([sys.executable, here.parent/'sieve28'/'check.py', '--emit'])
        assert len(profiles.splitlines()) == 74047
        exe = compile_cpp(work, 'turn39/search')
        result = subprocess.check_output([exe], input=profiles)
        assert result.splitlines() == (here/'records.txt').read_bytes().splitlines()
        rows = [list(map(int, row.split())) for row in result.splitlines()]
        print('Centers passing the first filter', len(rows))
        print('Core searches', sum(x[-2] for x in rows))
        print('Recursive calls', sum(x[-1] for x in rows))

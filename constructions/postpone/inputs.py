"""Fetch or check public numerical inputs. No external code is run."""
from hashlib import sha256
from pathlib import Path
import sys
import urllib.request

COMMIT = 'cd104994c78e1ee00438546f65556e89fe9f1cdb'
BASE = ('https://raw.githubusercontent.com/Alswek123/'
        f'no-three-in-line-ordered-sweeps/{COMMIT}/followup/mono/angle160/')
HERE = Path(__file__).resolve().parent


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def get(folder, download=False):
    names = ['m160.dat']+[f'records/sector{i:02d}.txt' for i in range(32)]
    expected = {name: digest for digest,name in map(
        str.split, (HERE/'upstream.sha').read_text('ascii').splitlines())}
    check(set(names) == set(expected), 'manifest')
    for name in names:
        path = folder / name
        if not path.exists() and download:
            with urllib.request.urlopen(BASE + name, timeout=60) as source:
                data = source.read()
            check(sha256(data).hexdigest() == expected[name], name)
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(data)
        data = path.read_bytes().replace(b'\r\n', b'\n')
        check(sha256(data).hexdigest() == expected[name], name)
    print('Upstream SHA-256 checks passed for all 33 data files')


if __name__ == '__main__':
    get(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'upstream', True)

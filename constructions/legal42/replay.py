"""Reproduce the local exclusion for the accompanying explicit 42-sets."""
from pathlib import Path
import subprocess
import sys
import os
import tempfile
import argparse
p=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable Python assertions.")
arg=argparse.ArgumentParser()
arg.add_argument('--source',type=Path,default=p.parent/'halfturn28'/'trade.cpp')
opt=arg.parse_args()
subprocess.run([sys.executable,'-B',p/'check.py'],check=True)
expected=(p/'trades.txt').read_text().splitlines()
data=(p/'boards.txt').read_text()
assert len(expected)==len(data.splitlines())
depth=len(expected[0].split())-2
assert 1<=depth<=10
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'trade'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-march=native','-std=c++17',
                    opt.source,'-o',exe],check=True)
    a=subprocess.run([exe,str(depth)],input=data,text=True,capture_output=True,check=True)
    actual=[row.split(' time ')[0] for row in a.stdout.splitlines()]
    assert actual==expected
print('Full exclusion replayed through',depth,'deletions for',len(expected),'seeds.')

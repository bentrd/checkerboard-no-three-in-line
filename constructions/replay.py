"""Reproduce the finite reductions. No third-party Python packages required."""
import io
import os
from pathlib import Path
import subprocess
import tempfile
from prices import AXIS, cost, reflect, verify

ROOT = Path(__file__).resolve().parent


def compile_cpp(tmp, source, options=()):
    exe = Path(tmp)/Path(source).name
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',
                    *options, str(ROOT/(source+'.cpp')), '-o', str(exe)],check=True)
    return exe


def check_reflections(tmp):
    exe=compile_cpp(tmp,'reflection')
    for mode in ('mirror43','mirror44','other44','extra'):
        data=io.StringIO()
        cases=list(reflect(mode))
        parity=int(mode=='other44')
        print(parity,len(cases),file=data)
        print(*AXIS,file=data)
        for i in range(28):
            for j in range(i+2-parity,28,2):
                print(cost(i,27-j if parity else j),file=data)
        for fixed, slack, p, q in cases:
            print(len(fixed),slack,*fixed,*p,*q,file=data)
        print(mode,flush=True)
        subprocess.run([exe],input=data.getvalue(),text=True,check=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    verify()
    with tempfile.TemporaryDirectory() as tmp:
        check_reflections(tmp)

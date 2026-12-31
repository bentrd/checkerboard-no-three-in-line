"""Use the parent's independent arbitrary-precision implementation at selected pivots."""
import argparse
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--parent',type=Path,default=HERE.parent)
parser.add_argument('--upstream',type=Path)
args=parser.parse_args()
parent=args.parent.resolve()
sys.path.insert(0,str(parent))
import spot
h=spot.old_input((args.upstream or parent/'upstream').resolve())
groups=[tuple(map(int,row.split())) for row in (HERE/'profile.dat').read_text().splitlines()[1:]]
record=[tuple(map(int,row.split())) for row in (HERE/'coarse.txt').read_text().splitlines()]
# The parent recurses down to f=8. These successful groups all stop by f=4.
for idx in (1,527,1394,1955):
    spot.check(record[idx-1][2]<=spot.CUTOFF,'coarse target')
    spot.check(spot.replay(h,groups,idx)==record[idx-1],'coarse mismatch')
print('PASS selected arbitrary-precision checks')

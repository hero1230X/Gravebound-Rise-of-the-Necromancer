from pathlib import Path
import gzip, argparse
ROOT=Path(__file__).resolve().parent.parent
parser=argparse.ArgumentParser(description='Restore gzip-compressed geometry source files in this release folder')
parser.add_argument('--root',type=Path,default=ROOT/'RP/models/entity/dread_bastion')
args=parser.parse_args()
for src in sorted(args.root.glob('*.geo.json.gz')):
 dst=src.with_suffix('')
 dst.write_bytes(gzip.decompress(src.read_bytes()))
 print(f'Restored {src.name} -> {dst.name}')

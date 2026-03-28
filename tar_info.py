#!/usr/bin/env python3
"""TAR archive inspector."""
import sys, tarfile, json
from datetime import datetime

def inspect(filename):
    with tarfile.open(filename, 'r:*') as t:
        members = t.getmembers()
        total = sum(m.size for m in members)
        print(f"Archive: {filename}")
        print(f"Members: {len(members)} | Total size: {total:,} bytes\n")
        print(f"{'Mode':>10} {'Size':>10} {'Modified':>19}  Name")
        print('-' * 65)
        for m in members:
            mode = f"{'d' if m.isdir() else '-'}{'r' if m.mode&0o400 else '-'}{'w' if m.mode&0o200 else '-'}{'x' if m.mode&0o100 else '-'}"
            dt = datetime.fromtimestamp(m.mtime)
            print(f"{mode:>10} {m.size:>10,} {dt:%Y-%m-%d %H:%M:%S}  {m.name}")

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: tar_info.py <file.tar[.gz|.bz2|.xz]>"); sys.exit(1)
    if '--json' in sys.argv:
        with tarfile.open(sys.argv[1], 'r:*') as t:
            data = [{'name':m.name,'size':m.size,'mode':oct(m.mode),'mtime':m.mtime,'type':'dir' if m.isdir() else 'file'} for m in t.getmembers()]
            print(json.dumps(data, indent=2))
    else:
        inspect(sys.argv[1])

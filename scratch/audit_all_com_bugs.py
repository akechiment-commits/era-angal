# -*- coding: utf-8 -*-
import glob, os

files = glob.glob('ERB/COMF/COMF*.ERB')

# 3P系（MASTERと助手と奴隷の3人で行うコマンド）のリスト
THREESOME_COMS = ['COMF56.ERB', 'COMF62.ERB', 'COMF64.ERB', 'COMF65.ERB', 'COMF66.ERB', 'COMF68.ERB']

suspects_talent = []
suspects_stain = []
suspects_exp = []
suspects_abl = []

for p in sorted(files):
    fname = os.path.basename(p)
    if fname in THREESOME_COMS:
        continue
    with open(p, 'rb') as f:
        content = f.read()

    lines = content.splitlines()
    for i, line in enumerate(lines):
        # コメント除外
        code_part = line.split(b';')[0] if b';' in line else line

        if b'TALENT:MASTER:122' in code_part:
            suspects_talent.append((fname, i+1, line.decode('cp932', errors='replace').strip()))
        if b'STAIN:MASTER:' in code_part:
            suspects_stain.append((fname, i+1, line.decode('cp932', errors='replace').strip()))
        if b'EXP:MASTER:40' in code_part or b'EXP:MASTER:41' in code_part:
            suspects_exp.append((fname, i+1, line.decode('cp932', errors='replace').strip()))
        if b'ABL:MASTER:2' in code_part:
            suspects_abl.append((fname, i+1, line.decode('cp932', errors='replace').strip()))

print(f"=== TALENT:MASTER:122 in standard COMs ({len(suspects_talent)}) ===")
for fn, ln, s in suspects_talent:
    print(f"  {fn}:{ln} -> {s}")

print(f"\n=== STAIN:MASTER in standard COMs ({len(suspects_stain)}) ===")
for fn, ln, s in suspects_stain:
    print(f"  {fn}:{ln} -> {s}")

print(f"\n=== EXP:MASTER:40/41 in standard COMs ({len(suspects_exp)}) ===")
for fn, ln, s in suspects_exp:
    print(f"  {fn}:{ln} -> {s}")

print(f"\n=== ABL:MASTER:2 in standard COMs ({len(suspects_abl)}) ===")
for fn, ln, s in suspects_abl:
    print(f"  {fn}:{ln} -> {s}")

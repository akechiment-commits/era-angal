# -*- coding: utf-8 -*-
import os, glob

# 全ての COMF*.ERB を検査する
com_files = glob.glob('ERB/COMF/COMF*.ERB')
print(f"Total COMF files: {len(com_files)}")

issues = []

for p in com_files:
    with open(p, 'rb') as f:
        content = f.read()
    
    # TALENT:MASTER:122 == 0 で EXP:40 を判定しているものを探す
    # (ただしダブルフェラCOM62やダブル素股COM68など、明示的にMASTER相手の3Pコマンドは除く)
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if b'EXP:40' in line or b'EXPNAME:40' in line:
            # 前後10行を見る
            context = lines[max(0, i-7):min(len(lines), i+3)]
            ctx_text = b"\n".join(context)
            if b'TALENT:MASTER:122' in ctx_text:
                issues.append((p, i+1, ctx_text))

print(f"Found {len(issues)} occurrences of TALENT:MASTER:122 around EXP:40:")
for path, line_no, ctx in issues:
    print(f"--- {path}:{line_no} ---")
    try:
        print(ctx.decode('cp932'))
    except:
        print(ctx)

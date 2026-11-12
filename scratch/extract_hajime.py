
import os, glob

with open('scratch/hajime_info.txt', 'w', encoding='utf-8') as fo:
    for fpath in glob.glob('tools/output/*はじめ*'):
        base = os.path.basename(fpath)
        fo.write(f'\n\n=== {fpath} ===\n')
        for enc in ['utf-8', 'cp932', 'euc-jp']:
            try:
                with open(fpath, 'r', encoding=enc) as f:
                    fo.write(f.read()[:5000])
                break
            except Exception:
                pass

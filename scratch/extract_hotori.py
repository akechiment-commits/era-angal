
import os, glob

with open('scratch/hotori_info.txt', 'w', encoding='utf-8') as fo:
    if os.path.exists('scratch/hotori_setting_utf8.txt'):
        fo.write('=== scratch/hotori_setting_utf8.txt ===\n')
        with open('scratch/hotori_setting_utf8.txt', 'r', encoding='utf-8', errors='replace') as f:
            fo.write(f.read())
    
    for fpath in glob.glob('tools/output/*ほとり*'):
        base = os.path.basename(fpath)
        fo.write(f'\n\n=== {fpath} ===\n')
        for enc in ['utf-8', 'cp932', 'euc-jp']:
            try:
                with open(fpath, 'r', encoding=enc) as f:
                    fo.write(f.read()[:5000])
                break
            except Exception:
                pass

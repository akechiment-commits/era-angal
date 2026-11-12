import glob, hashlib, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
P = '【重要】このゲームの登場人物は全員20歳以上'
def has_phrase(p):
    data = open(p,'rb').read()[:700]
    return P.encode('cp932') in data or P.encode('utf-8') in data
erbs = sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','*_新設.ERB')))
misc = sorted(glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.txt'), recursive=True) + glob.glob(os.path.join(ROOT,'tools','era_angal_work','misc','**','*.md'), recursive=True))
print('ERB with header:', sum(1 for p in erbs if has_phrase(p)), '/', len(erbs))
print('MISC with header:', sum(1 for p in misc if has_phrase(p)), '/', len(misc))
c3 = [p for p in erbs if os.path.basename(p).startswith('CHAR_03_')][0]
print('CHAR_03 sha256:', hashlib.sha256(open(c3,'rb').read()).hexdigest())
def st(p):
    r = subprocess.run(['git','-C',ROOT,'status','--porcelain','--',p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.strip()[:2] if r.stdout.strip() else 'clean'
for pat in ['CHAR_39_*新設.ERB','CHAR_40_*新設.ERB']:
    for p in glob.glob(os.path.join(ROOT,'ERB','CHAR',pat)): print('status', os.path.basename(p).encode('unicode_escape').decode(), st(p))
for p in misc:
    b = os.path.basename(p)
    if b == 'KOUJO_RULES_今回の学び.md' or b == '口上作成手順書.md' or b.startswith('口上作業手引書_現行版') or (b.startswith('CHAR_39_') and '設定' in b):
        print('status', b.encode('unicode_escape').decode(), st(p))
r = subprocess.run(['git','-C',ROOT,'log','--oneline','-3'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.stdout)
# head sample of CHAR_39 ERB (first 4 lines decoded)
d = open([p for p in erbs if os.path.basename(p).startswith('CHAR_39_')][0],'rb').read().decode('cp932')
print('\n'.join(d.split('\r\n')[:5]))

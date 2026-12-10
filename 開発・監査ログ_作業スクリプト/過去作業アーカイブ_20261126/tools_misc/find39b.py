import glob, io, os, time, subprocess
now = time.time()
roots = [r'C:\Users\guile\era-angal\tools', r'C:\Users\guile\era-angal\scratch']
for base in roots:
    for p in glob.glob(os.path.join(base,'**','*'), recursive=True):
        if os.path.isfile(p):
            try: mt = os.path.getmtime(p)
            except: continue
            if now - mt < 36*3600 and os.path.getsize(p) > 100000:
                b = os.path.basename(p)
                if '\u65b0\u8a2d' in b or '39' in b:
                    print(time.strftime('%m-%d %H:%M', time.localtime(mt)), os.path.getsize(p), p.encode('unicode_escape').decode())
# HEAD size of the file
r = subprocess.run(['git','show','HEAD:ERB/CHAR/CHAR_39_\u51ac\u6728\u3082\u3082_\u65b0\u8a2d.ERB'], cwd=r'C:\Users\guile\era-angal', capture_output=True)
print('HEAD version bytes:', len(r.stdout))
# manifest: what the WIP looked like (dialogue count + hashes)
import json
man = json.loads(io.open(r'C:\Users\guile\era-angal\tools\annot_manifest.json', encoding='utf-8').read())
for k,v in man.items():
    if 'CHAR_39' in k or 'CHAR_40' in k: print(k, v)
# backup before_completion dialogue/code hashes under same scheme
def hashes(path):
    d = io.open(path,'rb').read().decode('cp932')
    dlg = [l for l in d.split('\r\n') if 'PRINTFORM' in l and '\u300c' in l]
    code = []
    for l in d.split('\r\n'):
        s = l.strip()
        if s.startswith(';') or s == '': continue
        if '\t;' in l: l = l.split('\t;')[0]
        code.append(l)
    import hashlib
    return hashlib.sha256('\n'.join(dlg).encode('utf-8')).hexdigest(), hashlib.sha256('\n'.join(code).encode('utf-8')).hexdigest(), len(dlg)
bp = r'C:\Users\guile\era-angal\tools\backups\char39_before_completion_20261105\CHAR_39_\u51ac\u6728\u3082\u3082_\u65b0\u8a2d.ERB'
print('backup_before_completion hashes:', hashes(bp))
nd = r'C:\Users\guile\era-angal\tools\backups\char39_before_new_dialogue_20261104\CHAR_39_\u51ac\u6728\u3082\u3082_\u65b0\u8a2d.ERB'
print('backup_before_new_dialogue hashes:', hashes(nd))

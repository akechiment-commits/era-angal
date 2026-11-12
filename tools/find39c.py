import glob, io, os, hashlib, json
def hashes(path):
    d = io.open(path,'rb').read().decode('cp932')
    dlg = [l for l in d.split('\r\n') if 'PRINTFORM' in l and '\u300c' in l]
    code = []
    for l in d.split('\r\n'):
        s = l.strip()
        if s.startswith(';') or s == '': continue
        if '\t;' in l: l = l.split('\t;')[0]
        code.append(l)
    return {'dlg': hashlib.sha256('\n'.join(dlg).encode('utf-8')).hexdigest(),
            'code': hashlib.sha256('\n'.join(code).encode('utf-8')).hexdigest(),
            'ndlg': len(dlg), 'bytes': os.path.getsize(path)}
man = json.loads(io.open(r'C:\Users\guile\era-angal\tools\annot_manifest.json', encoding='utf-8').read())
wip = man[[k for k in man if 'CHAR_39' in k][0]]
print('WIP (lost) target:', wip)
for pat in [r'C:\Users\guile\era-angal\tools\backups\char39_before_completion_20261105\*.ERB',
            r'C:\Users\guile\era-angal\tools\backups\char39_before_new_dialogue_20261104\*.ERB',
            r'C:\Users\guile\era-angal\tools\conform_stage\CHAR_39_*.ERB',
            r'C:\Users\guile\era-angal\tools\backups\tpl_conform_20261104\CHAR_39_*.ERB']:
    for p in glob.glob(pat):
        h = hashes(p)
        print(os.path.basename(os.path.dirname(p)), h, 'DLG-MATCH' if h['dlg']==wip['dlg'] else '', 'CODE-MATCH' if h['code']==wip['code'] else '')
cur = glob.glob(r'C:\Users\guile\era-angal\ERB\CHAR\CHAR_39_*.ERB')
cur = [p for p in cur if '\u65b0\u8a2d' in p][0]
print('current file:', hashes(cur))

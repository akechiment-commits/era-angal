import glob, io, os, hashlib, json, sys
ROOT = r'C:\Users\guile\era-angal'
paths = [os.path.join(ROOT,'ERB','KOUJO','KOUJO_TEMPLATE_\u65b0\u8a2d\u5834\u9762\u7de8.ERB')]
paths += sorted(glob.glob(os.path.join(ROOT,'ERB','CHAR','CHAR_*_\u65b0\u8a2d.ERB')))
man = {}
for p in paths:
    d = io.open(p,'rb').read().decode('cp932')
    dlg = [l for l in d.split('\r\n') if 'PRINTFORM' in l and '\u300c' in l]
    code = []
    for l in d.split('\r\n'):
        s = l.strip()
        if s.startswith(';') or s == '': continue
        if '\t;' in l: l = l.split('\t;')[0]
        code.append(l)
    man[os.path.basename(p).encode('unicode_escape').decode()] = {
        'dlg': hashlib.sha256('\n'.join(dlg).encode('utf-8')).hexdigest(),
        'code': hashlib.sha256('\n'.join(code).encode('utf-8')).hexdigest(),
        'ndlg': len(dlg)}
mode = sys.argv[1]
if mode == 'save':
    io.open(os.path.join(ROOT,'tools','annot_manifest.json'),'w',encoding='utf-8').write(json.dumps(man))
    print('saved', len(man))
else:
    old = json.loads(io.open(os.path.join(ROOT,'tools','annot_manifest.json'),encoding='utf-8').read())
    bad = 0
    for k, v in man.items():
        o = old.get(k)
        if not o or o['dlg'] != v['dlg'] or o['code'] != v['code']:
            print('CHANGED-CODE', k); bad += 1
    print('files:', len(man), 'code/dlg changed:', bad)

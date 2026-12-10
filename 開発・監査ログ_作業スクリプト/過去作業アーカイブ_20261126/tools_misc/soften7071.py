import glob, io, os, subprocess, importlib.util
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','soften7071_log.txt'),'w',encoding='utf-8')
def sh(args):
    r = subprocess.run(args, cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', errors='replace') + r.stderr.decode('utf-8', errors='replace')
spec = importlib.util.spec_from_file_location('soften', os.path.join(ROOT,'tools','soften.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
for pat in ['CHAR_70_*_\u65b0\u8a2d.ERB','CHAR_71_*_\u65b0\u8a2d.ERB']:
    p = glob.glob(os.path.join(ROOT,'ERB','CHAR',pat))[0]
    text = io.open(p,'rb').read().decode('cp932')
    b = S.dlg_code(text)
    lines = text.split('\r\n')
    st = next(i for i,l in enumerate(lines) if l.startswith('@KOJO_CASINO_SACRIFICE'))
    en = next((i for i in range(st+1,len(lines)) if lines[i].startswith('@')), len(lines))
    reps = S.REPS[0:5] + ([S.REPS[6]] if S.REPS[6][0][0] in text else [])
    done = 0
    for old, new in reps:
        hit = None
        for i in range(st, en-len(old)+1):
            if lines[i:i+len(old)] == old: hit = i; break
        assert hit is not None, f'{os.path.basename(p)}: not found {old[0][:30]}'
        lines[hit:hit+len(old)] = new; done += 1
    new_text = '\r\n'.join(lines)
    assert S.dlg_code(new_text) == b, 'code/dialogue changed'
    io.open(p,'wb').write(new_text.encode('cp932'))
    log.write(f'OK {os.path.basename(p)} reps={done} status=[{sh(["git","status","--porcelain","--",os.path.relpath(p,ROOT)]).strip()}]\n')
log.close()
print('done')

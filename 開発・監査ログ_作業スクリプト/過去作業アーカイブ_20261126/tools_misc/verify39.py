import io, os, hashlib
ROOT = r'C:\Users\guile\era-angal'
log = io.open(os.path.join(ROOT,'tools','verify39_log.txt'),'w',encoding='utf-8')
p = os.path.join(ROOT,'tools','char39_reconstructed.ERB')
b = io.open(p,'rb').read()
d = b.decode('cp932'); lines = d.split('\r\n')
dlg = [l for l in lines if 'PRINTFORM' in l and '「' in l]
code = []
for l in lines:
    s = l.strip()
    if s.startswith(';') or s == '': continue
    if '\t;' in l: l = l.split('\t;')[0]
    code.append(l)
log.write('bytes=%d\n' % len(b))
log.write('file sha256=%s\n' % hashlib.sha256(b).hexdigest())
log.write('dlg=%s ndlg=%d\n' % (hashlib.sha256('\n'.join(dlg).encode('utf-8')).hexdigest(), len(dlg)))
log.write('code=%s\n' % hashlib.sha256('\n'.join(code).encode('utf-8')).hexdigest())
log.write('target dlg=71ed5e13859a975c46afae729868f46c3f42902b369d6f562e06c954ed7485d2\n')
log.write('target code=dcc88cf69341d979b5757163f0b5dabb297beede3137e2fd97cfa7d4ea3885e7\n')
# confirm live file untouched by us: just report its size/mtime, do not modify
live = [x for x in os.listdir(os.path.join(ROOT,'ERB','CHAR')) if x.startswith('CHAR_39') and x.endswith('.ERB')]
for x in live:
    fp = os.path.join(ROOT,'ERB','CHAR',x)
    log.write('live file size=%d\n' % os.path.getsize(fp))
log.close()
print('done')

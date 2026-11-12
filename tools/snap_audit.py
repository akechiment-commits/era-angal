import os, zipfile, subprocess, io
root = r'C:\Users\guile\era-angal'
out = r'C:\Users\guile\era-angal\tools\audit_snapshot.zip'
n = 0
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for sub in ('ERB', 'CSV'):
        for dp, dns, fns in os.walk(os.path.join(root, sub)):
            for fn in fns:
                p = os.path.join(dp, fn)
                z.write(p, os.path.relpath(p, root)); n += 1
r = subprocess.run(['git','-C',root,'rev-parse','--short','HEAD'], capture_output=True, text=True)
head = r.stdout.strip()
r2 = subprocess.run(['git','-C',root,'status','--porcelain'], capture_output=True, text=True)
changed = len([l for l in r2.stdout.splitlines() if l.strip()])
with io.open(r'C:\Users\guile\era-angal\tools\audit_snapshot_info.txt','w',encoding='utf-8') as f:
    f.write('files=%d head=%s changed=%d size=%d\n' % (n, head, changed, os.path.getsize(out)))
print('OK')

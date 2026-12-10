import shutil, os, hashlib, io, subprocess
root = r'C:\Users\guile\era-angal'
dst = os.path.join(root, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_新設場面編.ERB')
bdir = os.path.join(root, 'tools', 'backups', 'tpl_reconcile_20261103')
os.makedirs(bdir, exist_ok=True)
shutil.copy(dst, os.path.join(bdir, 'KOUJO_TEMPLATE_新設場面編_before.ERB'))
src = os.path.join(root, 'tools', 'reconciled_tpl_20261103.ERB')
shutil.copy(src, dst)
h = hashlib.sha256(io.open(dst, 'rb').read()).hexdigest()
print('dst sha256:', h)
print('backup done, dst size:', os.path.getsize(dst))

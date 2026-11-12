# -*- coding: utf-8 -*-
# Load test on a COPY of the current tree (run ON the PC). Time-boxed.
import glob, os, shutil, subprocess, time
SRC = r'C:\Users\guile\era-angal'
DST = r'C:\Users\guile\era_test_20261031'
OUT = os.path.join(SRC, 'tools', 'loadtest_out.txt')
def log(s):
    with open(OUT, 'a', encoding='utf-8') as f: f.write(s + '\n')
    print(s)
open(OUT, 'w', encoding='utf-8').close()
# existing emuera processes?
tl = subprocess.run(['tasklist'], capture_output=True, text=True, errors='replace').stdout
emus = [l for l in tl.split('\n') if 'muera' in l.lower()]
log('running emuera processes before: %d' % len(emus))
for l in emus: log('  ' + l.strip()[:100])
if os.path.exists(r'C:\Users\guile\era_test_hated'):
    shutil.rmtree(r'C:\Users\guile\era_test_hated', ignore_errors=True)
    log('removed old era_test_hated')
if os.path.exists(DST): shutil.rmtree(DST, ignore_errors=True)
shutil.copytree(os.path.join(SRC, 'ERB'), os.path.join(DST, 'ERB'))
shutil.copytree(os.path.join(SRC, 'CSV'), os.path.join(DST, 'CSV'))
for f in glob.glob(os.path.join(SRC, '*.exe')) + glob.glob(os.path.join(SRC, '*.ini')):
    shutil.copy2(f, DST)
exes = glob.glob(os.path.join(DST, 'Emuera.NET*.exe'))
assert exes, 'no Emuera.NET exe'
exe = exes[0]
log('launching copy: ' + os.path.basename(exe))
p = subprocess.Popen([exe], cwd=DST)
log('pid %d' % p.pid)
cpu0 = None
for w in range(15):
    time.sleep(6)
    if p.poll() is not None:
        log('process exited with code %s after ~%ds' % (p.returncode, (w + 1) * 6)); break
    lg = os.path.join(DST, 'emuera.log')
    sz = os.path.getsize(lg) if os.path.exists(lg) else -1
    log('t=%ds alive, emuera.log size=%s' % ((w + 1) * 6, sz))
else:
    log('still alive after 90s (load likely completed; title screen waiting)')
lg = os.path.join(DST, 'emuera.log')
if os.path.exists(lg):
    data = open(lg, 'rb').read().decode('cp932', errors='replace')
    log('--- emuera.log (%d bytes) ---' % len(data))
    for l in data.split('\n')[-40:]: log(l)
else:
    log('no emuera.log produced')
subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
log('killed test process tree')

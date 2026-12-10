import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
erb = [p for p in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_03_*.ERB')) if p.endswith('_新設.ERB')][0]
misc = os.path.join(ROOT, 'tools', 'era_angal_work', 'misc')
recs = sorted(p for p in glob.glob(os.path.join(misc, 'CHAR_03_*.txt')) if '整合記録' in p)
paths = [erb] + recs
def run(*args):
    r = subprocess.run(['git', '-C', ROOT, *args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode)
    if r.stdout.strip(): print(r.stdout.strip()[:600])
    if r.returncode != 0: print('STDERR:', r.stderr.strip()[:600])
    return r
run('add', '--', *paths)
r = run('status', '--porcelain', '--', *paths)
run('commit', '-m', 'CHAR_03 Chiyo koujo: one line per pattern - expand ASSI groups to RAND:6, hated subgroups to RAND:4', '--', *paths)
run('log', '-1', '--oneline')

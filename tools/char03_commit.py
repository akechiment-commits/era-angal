import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
erb = [p for p in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_03_*.ERB')) if p.endswith('_新設.ERB')][0]
rec = os.path.join(ROOT, 'tools', 'era_angal_work', 'misc', 'CHAR_03_ちよ_整合記録.txt')
def run(*args):
    r = subprocess.run(['git', '-C', ROOT, *args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode)
    if r.stdout.strip(): print(r.stdout.strip()[:400])
    if r.returncode != 0: print('STDERR:', r.stderr.strip()[:400])
    return r
run('add', '--', erb, rec)
run('status', '--porcelain', '--', erb, rec)
run('commit', '-m', 'CHAR_03 ちよ新設口上を再編（全場面フル記入・声ドリフト修正・流産行を臨月へ）', '--', erb, rec)
run('log', '-1', '--oneline')

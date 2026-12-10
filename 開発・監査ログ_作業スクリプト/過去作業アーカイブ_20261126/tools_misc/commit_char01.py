import glob, os, subprocess
root = r'C:\Users\guile\era-angal'
target = [t for t in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_01_*_*.ERB')) if '新設' in t]
assert len(target) == 1
rec = os.path.join(root, 'tools', 'era_angal_work', 'misc', 'CHAR_01_かなえ_整合記録.txt')
assert os.path.exists(rec)
def git(*args):
    r = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('$ git', args[0], '->', r.returncode)
    if r.stdout.strip(): print(r.stdout.strip()[:600])
    if r.returncode != 0: print('ERR:', r.stderr.strip()[:400])
    return r
git('add', '--', target[0], rec)
git('status', '--porcelain', '--', target[0], rec)
git('commit', '-m', 'CHAR_01 かなえ新設: 助手口上157枠を完成、空欄・流産台詞・待機申告ほか不整合を修正', '--', target[0], rec)
git('log', '-1', '--format=%H %s')

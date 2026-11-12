import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'undress_before_20261031')
wanted = set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))
paths = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) if os.path.basename(f) in wanted]
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_02_*_新設.ERB'))
paths = sorted(set(paths))
print('staging', len(paths), 'files (expect 76)')
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'feat: 服脱がせの失敗を撤廃し、嫌悪時の脱衣口上（初回/2回目以降）を追加\n\n- [850]服を脱がせる判定: 実行値不足でも失敗にならず、合意無しで押し倒せる（無理やり脱がせた場合は従来通り好感度-50）\n- 脱衣口上の全呼び出し箇所に嫌悪分岐を配線し、脱がされた経験フラグ（CFLAG:1299）で初回/2回目以降を分岐\n- 全72人＋テンプレートに足場、かなえ・ゆきは台詞記入済み'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:200])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-2'])[1])
st = run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1]
print('remaining dirty:', len([l for l in st.splitlines() if l.strip()]))

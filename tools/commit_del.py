import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'nextplay_removed_20261101')
wanted = set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))
paths = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) if os.path.basename(f) in wanted]
paths = sorted(set(paths))
print('staging', len(paths))
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
print('add rc', run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
msg = 'remove: 次回行動予約システムを削除（未使用のため）\n\n- YU-SYS から予約の処理関数7個と呼び出し3箇所を削除（履歴記録や主導権判定などの別機能は残置）\n- 全72人＋テンプレートの予約時口上セクションを削除\n- 直前に追加した予約用の嫌悪分岐（Part 14）も合わせて削除'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:150])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-2'])[1])

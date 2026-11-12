import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
paths = []
BK = os.path.join(ROOT, 'tools', 'backups', 'part13_before_20261031')
for b in glob.glob(os.path.join(BK, '*.ERB')):
    paths.append(os.path.join(ROOT, 'ERB', os.path.basename(b)))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
paths = sorted(set(paths))
print('staging', len(paths), 'files')
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
rc, out = run(['git', '-C', ROOT, 'add', '--'] + paths)
print('add rc', rc, out[:200])
msg = 'feat: 嫌悪分岐 Part 13 を追加（拒否・パラメータ変動・絶頂・射精・噴乳・刻印・パートナー解除/就任・朝挨拶・休憩・待機・コマンド後・カウンター・気絶・妊娠・イベント場面）\n\n- 各ディスパッチ/呼び出し箇所に嫌悪フックを配線（通常口上より優先、未記入なら通常口上にフォールバック）\n- 全72人＋テンプレートに Part 13 の足場を追加\n- かなえ・ゆきは全場面の台詞を記入済み'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:300])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-3'])[1])
print('remaining dirty (tracked):', run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1][:200])

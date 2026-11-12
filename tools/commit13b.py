import glob, os, subprocess
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'part13_before_20261031')
wanted = set(os.path.basename(b) for b in glob.glob(os.path.join(BK, '*.ERB')))
paths = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if os.path.basename(f) in wanted:
        paths.append(f)
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_01_*_新設.ERB'))
paths += glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_02_*_新設.ERB'))
paths = sorted(set(paths))
print('staging', len(paths), 'files')
assert len(paths) == 81, len(paths)
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')
rc, out = run(['git', '-C', ROOT, 'add', '--'] + paths)
print('add rc', rc, out[:200])
msg = 'feat: 嫌悪分岐 Part 13 を追加（拒否・パラメータ変動・絶頂・射精・噴乳・刻印・パートナー解除/就任・朝挨拶・休憩・待機・コマンド後・カウンター・気絶・妊娠・イベント場面）\n\n- 各ディスパッチ/呼び出し箇所に嫌悪フックを配線（通常口上より優先、未記入なら通常口上にフォールバック）\n- 全72人＋テンプレートに Part 13 の足場を追加\n- かなえ・ゆきは全場面の台詞を記入済み'
rc, out = run(['git', '-C', ROOT, 'commit', '-m', msg])
print('commit rc', rc, out[:200])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-2'])[1])
st = run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1]
print('remaining dirty count:', len([l for l in st.splitlines() if l.strip()]))

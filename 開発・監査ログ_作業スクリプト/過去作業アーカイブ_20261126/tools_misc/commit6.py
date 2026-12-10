import glob, subprocess
ROOT = r'C:\Users\guile\era-angal'
def ff(fname, exact=False):
    for f in glob.glob(ROOT + r'\ERB\*.ERB'):
        ls = open(f, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')
        if any((l == fname) if exact else l.startswith(fname) for l in ls):
            return f
    raise SystemExit(fname)
paths = [ff('@USE_ITEM'), ff('@KOJO_JUN', exact=True)]
msg = 'fix: アイテムは使用可能のまま、嫌悪時は口上だけ非表示に変更\n\n- @USE_ITEM の対象除外を取り消し（アイテム自体は使える）\n- @KOJO_JUN: アイテム使用シーン（TFLAG:600=50-59,61,62）で対象が嫌悪中なら口上を表示しない'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')
print(run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
print(run(['git', '-C', ROOT, 'commit', '-m', msg])[0])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-3'])[1])
print('dirty:', run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1][:120])

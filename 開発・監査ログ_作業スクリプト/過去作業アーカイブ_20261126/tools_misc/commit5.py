import glob, subprocess
ROOT = r'C:\Users\guile\era-angal'
def find_func_file(fname):
    for f in glob.glob(ROOT + r'\ERB\*.ERB'):
        if any(l.startswith(fname) for l in open(f, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')):
            return f
    raise SystemExit(fname)
paths = [find_func_file('@SELECT_ASSI'), find_func_file('@USE_ITEM')]
msg = 'block: 嫌悪キャラへのアイテム使用と助手指名を禁止\n\n- @USE_ITEM: 対象リストから好感度-100以下のキャラを除外\n- @SELECT_ASSI: 一覧と選択の両方で好感度-100以下のキャラを除外'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')
print(run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
print(run(['git', '-C', ROOT, 'commit', '-m', msg])[0])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-2'])[1])
print('dirty:', run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1][:80])

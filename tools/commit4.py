import glob, subprocess
ROOT = r'C:\Users\guile\era-angal'
def find(rel):
    hits = glob.glob(ROOT + '\\' + rel + '*.ERB')
    assert len(hits) == 1, (rel, hits); return hits[0]
paths = [find(r'ERB\SHOP_ITEM_'), find(r'ERB\EVENT_ETC_')]
msg = 'remove: 産卵を廃止\n\n- @SALEITEM_CHECK のアイテム79（黄色いキャンディ）販売解除を削除し常時販売停止に\n- @LAY_EGG 冒頭で RETURN（既存セーブで所持している場合も無効）'
def run(args):
    r = subprocess.run(args, capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')
print(run(['git', '-C', ROOT, 'add', '--'] + paths)[0])
print(run(['git', '-C', ROOT, 'commit', '-m', msg])[0])
print(run(['git', '-C', ROOT, 'log', '--oneline', '-2'])[1])
print('dirty:', run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'])[1][:100])

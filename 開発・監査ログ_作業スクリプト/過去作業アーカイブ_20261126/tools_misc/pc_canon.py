import shutil, os, glob
root = r'C:\Users\guile\era-angal'
out = os.path.join(root, 'tools', 'canon_dl')
os.makedirs(out, exist_ok=True)
misc = os.path.join(root, 'tools', 'era_angal_work', 'misc')
names = {}
for i, p in enumerate(sorted(glob.glob(os.path.join(misc, '*')))):
    b = os.path.basename(p)
    if b.startswith('口上作成手順書') and b.endswith('.md'): names[p] = 'tejunsho.md'
    elif b.startswith('引き継ぎ'): names[p] = 'handover_v23.txt'
    elif '追加10' in b: names[p] = 'tejunsho_add10.md'
    elif '補足' in b: names[p] = 'hosoku.md'
    elif '整合' in b: names[p] = 'seigo_guide.md'
v3 = os.path.join(root, 'tools', 'v3prompt', '引き継ぎ書_v4.txt')
if os.path.exists(v3): names[v3] = 'handover_v4.txt'
for p, n in names.items():
    shutil.copy(p, os.path.join(out, n)); print('copied', n, os.path.getsize(p))
# CHAR_01 current file + kanae primary dialogue
shutil.copy(os.path.join(root, 'ERB', 'CHAR', 'CHAR_01_三善かなえ_新設.ERB'), os.path.join(out, 'char01_new.ERB'))
print('copied char01_new.ERB', os.path.getsize(os.path.join(out, 'char01_new.ERB')))
for p in glob.glob(os.path.join(root, 'tools', 'output', '*')):
    if 'かなえ' in os.path.basename(p):
        shutil.copy(p, os.path.join(out, 'kanae_primary.txt')); print('copied kanae_primary.txt from', os.path.basename(p).encode('unicode_escape').decode(), os.path.getsize(p))

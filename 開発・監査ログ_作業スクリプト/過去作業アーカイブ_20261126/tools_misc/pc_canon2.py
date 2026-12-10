import shutil, os
root = r'C:\Users\guile\era-angal'
out = os.path.join(root, 'tools', 'canon_dl')
os.makedirs(out, exist_ok=True)
misc = os.path.join(root, 'tools', 'era_angal_work', 'misc')
MAP = [
 (os.path.join(misc, '口上作成手順書.md'), 'tejunsho.md'),
 (os.path.join(misc, '引き継ぎ書_v23.txt'), 'handover_v23.txt'),
 (os.path.join(misc, '口上作成手順書_追加10コマンド版_v1.md'), 'tejunsho_add10.md'),
 (os.path.join(misc, '手順書補足_実装の抜けメモ.md'), 'hosoku.md'),
 (os.path.join(misc, '口上加筆_整合作業ガイド.md'), 'seigo_guide.md'),
 (os.path.join(root, 'tools', 'v3prompt', '引き継ぎ書_v4.txt'), 'handover_v4.txt'),
 (os.path.join(root, 'tools', 'output', 'かなえ.txt'), 'kanae_primary.txt'),
 (os.path.join(root, 'tools', 'output', 'かなえ_転校生.txt'), 'kanae_tenkousei.txt'),
 (os.path.join(root, 'tools', 'output', 'かなえ_関係性分析.txt'), 'kanae_relations.txt'),
]
for src, n in MAP:
    assert os.path.exists(src), src
    shutil.copy(src, os.path.join(out, n))
    print('OK', n, os.path.getsize(src))

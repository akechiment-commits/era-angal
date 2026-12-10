import re

with open('ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

current_case = ''
dialogues = []
for idx, line in enumerate(lines):
    m_case = re.match(r'^\s*CASE\s+(\d+)\s*(?:;([^\r\n]*))?', line)
    if m_case:
        name = m_case.group(2).strip() if m_case.group(2) else ''
        current_case = f'CASE {m_case.group(1)} ({name})'
    m_d = re.search(r'PRINTFORMW\s*「(.*)」', line)
    if m_d:
        dialogues.append((idx + 1, current_case, m_d.group(1)))

patterns = [
    (r'お互い', 'お互い'),
    (r'同時に', '同時に'),
    (r'交互に', '交互に'),
    (r'交代で', '交代で'),
    (r'ダブル', 'ダブル'),
    (r'ご奉仕中', 'ご奉仕中'),
    (r'してあげる[ねわよ☆♪]', 'してあげる'),
    (r'しちゃう[ねわよ☆♪]', 'しちゃうね'),
    (r'する[ねわ☆♪]', 'するね'),
    (r'のね[☆♪\?？!！…]', 'のね'),
    (r'なのね[☆♪\?？!！…]', 'なのね'),
    (r'わけね', 'わけね'),
    (r'オナホ', 'オナホ'),
    (r'ローター', 'ローター'),
    (r'バイブ', 'バイブ'),
    (r'コンドーム', 'コンドーム'),
    (r'ゴム', 'ゴム'),
    (r'ペニス', 'ペニス'),
    (r'アナル', 'アナル'),
    (r'クリトリス', 'クリトリス'),
    (r'クンニ', 'クンニ'),
    (r'フェラ', 'フェラ'),
    (r'パイズリ', 'パイズリ'),
    (r'素股', '素股'),
    (r'足扱き', '足扱き'),
    (r'手淫', '手淫'),
    (r'搾乳', '搾乳'),
    (r'浣腸', '浣腸'),
    (r'アイマスク', 'アイマスク'),
    (r'目隠し', '目隠し'),
    (r'ボールギャグ', 'ボールギャグ'),
    (r'ギャグ', 'ギャグ'),
    (r'縄', '縄'),
    (r'鞭', '鞭'),
    (r'スパンキング', 'スパンキング'),
    (r'針', '針'),
    (r'三角木馬', '三角木馬'),
    (r'木馬', '木馬'),
    (r'首絞め', '首絞め'),
    (r'首を絞め', '首を絞め'),
    (r'お口で', 'お口で'),
    (r'お尻で', 'お尻で'),
    (r'胸で', '胸で'),
    (r'足で', '足で'),
    (r'手で', '手で'),
    (r'舌で', '舌で'),
    (r'指で', '指で'),
]

hits = []
for l, c, d in dialogues:
    matched = []
    for pat, label in patterns:
        if re.search(pat, d):
            matched.append(label)
    if matched:
        hits.append((l, c, d, matched))

print(f'Total dialogues: {len(dialogues)}')
print(f'Total matching dialogues: {len(hits)}')

with open('scratch/all_potential_commentary_k66.txt', 'w', encoding='utf-8') as out:
    for l, c, d, m in hits:
        tags = ','.join(m)
        out.write(f'L{l} {c} [{tags}]: {d}\n')

print('Wrote to scratch/all_potential_commentary_k66.txt')

import re

with open('scratch/all_1680_dialogues_k66.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

targets = []
for line in lines:
    parts = line.strip().split('\t')
    if len(parts) == 3:
        l, c, d = parts
        reasons = []
        if re.search(r'お互い', d): reasons.append('お互い')
        if re.search(r'同時に', d): reasons.append('同時に')
        if re.search(r'交互に', d): reasons.append('交互に')
        if re.search(r'ダブル', d): reasons.append('ダブル')
        if re.search(r'ご奉仕中', d): reasons.append('ご奉仕中')
        if re.search(r'オナホ', d): reasons.append('オナホ')
        if re.search(r'ゴムを?(外して|つけ|被せ)', d): reasons.append('ゴム操作')
        if re.search(r'(?:お口|手|胸|足|舌|指|お尻)で(?:.*)(?:舐め|吸い|擦り|挟み|突い|撫で|触り|愛し|イき|果て|受け止め|味わ|動か|奉仕|キス|探検|迎え撃|奪|操作|果てる)', d):
            reasons.append('部位動作解説')
        if re.search(r'(?:お口|手|胸|足|舌|指)を(?:.*)(?:動か|挟み|押し付|絡ま|這わせ)', d):
            reasons.append('部位動作実況')
        if re.search(r'(?:してあげるね|してあげるわ|してあげるの|しちゃうね☆|しちゃうわね☆|しちゃうね♪|しちゃうわ♪)', d):
            if re.search(r'(?:撫で|動かし|挟ん|擦り|吸い|舐め|包ん|愛し|キスし|甘噛みし|梳かし|奉仕|スリスリ|マッサージ)', d):
                reasons.append('行為宣言')
        if re.search(r'(?:のね|なのね|わけね)[☆♪\?？!！…]*$', d):
            if re.search(r'(?:舐め合|受け止め|味わ|繋が|縛ら|撫でら|愛され|突かれ|入ってく|動かす|イチャイチャ|責め立)', d):
                reasons.append('状況解説オウム返し')
        if re.search(r'跨がって.*(?:受け止め|腰を下ろ|キスし)', d):
            reasons.append('体位実況')
        if reasons:
            targets.append((l, c, d, reasons))

print(f'Total targets identified: {len(targets)}')
with open('scratch/all_commentary_targets.txt', 'w', encoding='utf-8') as out:
    for l, c, d, r in targets:
        tag_str = ','.join(r)
        out.write(f'L{l} {c} [{tag_str}]: {d}\n')

for l, c, d, r in targets[:25]:
    print(f'L{l} {c} [{r}]: {d}')

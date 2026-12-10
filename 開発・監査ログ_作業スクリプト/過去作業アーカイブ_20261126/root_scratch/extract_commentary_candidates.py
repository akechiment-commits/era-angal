import re

with open('scratch/all_1680_dialogues_k66.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

candidates = []
for line in lines:
    parts = line.strip().split('\t')
    if len(parts) == 3:
        l, c, d = parts
        l_num = int(l)

        # Skip anti-repulsion / hatred lines where "〜しない", "軽蔑するわ" etc are completely natural
        # We want to catch unnatural commentary during normal / sexual / daily acts
        reasons = []

        # 1. Mutual / simultaneous / dual
        if re.search(r'お互い', d): reasons.append('お互い')
        if re.search(r'同時に', d): reasons.append('同時に')
        if re.search(r'交互に', d): reasons.append('交互に')
        if re.search(r'交代で', d): reasons.append('交代で')
        if re.search(r'ダブル', d): reasons.append('ダブル')

        # 2. Body part + action commentary
        if re.search(r'(?:お口|手|胸|足|舌|指|お尻|秘部|奥|先端|蜜|唇|体|身体)で(?:.*)(?:舐め|吸い|擦り|挟み|突い|撫で|触り|愛し|イき|果て|受け止め|味わ|動か|奉仕|キス|探検|迎え撃|奪|操作|搾り|包み)', d):
            reasons.append('部位＋動作解説')

        # 3. Action declaration: 〜してあげる, 〜しちゃうね, etc.
        if re.search(r'(?:挟んで|動かして|綺麗にして|ご奉仕して|スリスリして|マッサージして|吸い出して|拭いて|装着して|被せて|外して|解いて|梳かして|愛して|可愛がって|包み込んで|搾り取って|目覚めさせて|舐めて)あげる', d):
            reasons.append('行為宣言(してあげる)')
        if re.search(r'(?:挟み込んじゃう|吸い付いちゃう|キスしちゃう|甘噛みしちゃう|迎え撃っちゃう|奪っちゃう|揉み合っちゃう|探検しちゃう|腰を揺らしちゃう|果てちゃう|動かしちゃう|抱きしめ合っちゃう|してあげ合っちゃう)(?:ね|わ|の|よ)', d):
            reasons.append('行為宣言(しちゃう)')

        # 4. Explaining the act: 〜するのね, 〜し合うの, etc.
        if re.search(r'(?:くわえ合|舐め合|吸い合|擦り合|揉み合|入り合|突き刺し合|味わい合|探検し合|抱きしめ合|愛し合|確かめ合|寄せ合)って', d):
            reasons.append('行為相互実況(合って)')
        if re.search(r'(?:くわえ合|舐め合|吸い合|擦り合|揉み合|入り合|突き刺し合|味わい合|探検し合|抱きしめ合|愛し合|確かめ合|寄せ合)うの', d):
            reasons.append('行為相互実況(合うの)')

        # 5. Commentary endings: 〜のね, 〜なのね on physical acts
        if re.search(r'(?:舐め合う|受け止める|味わう|外して|被せて|動かす|跨がる|揉み合う|擦り合わせる)(?:のね|なのね|わけね)', d):
            reasons.append('行為確認(のね)')

        # 6. Tools and specific items explained in speech
        if re.search(r'(?:オナホールを持って|ゴムを(?:つけ|外|被)|バイブで繋が|エプロンをつけてみた|櫛で.*梳か|針で突かれ|鞭で打たれ)', d):
            reasons.append('道具実況解説')

        # 7. Posture / position commentary
        if re.search(r'(?:跨がってお尻で|身をかがめてちゅって|自分で腰を下ろすね|前も後ろも同時に|耳元で甘い声を聴きながらお尻で|正面から繋がると.*お互い)', d):
            reasons.append('体位・状況実況')

        if reasons:
            candidates.append((l_num, c, d, reasons))

print(f'Total commentary candidates found: {len(candidates)}')
with open('scratch/candidates_detailed.txt', 'w', encoding='utf-8') as out:
    for l, c, d, r in candidates:
        out.write(f'L{l}\t{c}\t{",".join(r)}\t{d}\n')

for l, c, d, r in candidates[:30]:
    print(f'L{l} {c} [{",".join(r)}]: {d}')

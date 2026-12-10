# -*- coding: utf-8 -*-
import re

with open('ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

current_case_name = ""
current_func = ""
targets = []

for idx, line in enumerate(lines, 1):
    sl = line.strip()
    if sl.startswith('@'):
        current_func = sl.split()[0]
        current_case_name = ""
    m_case = re.match(r'^\s*CASE\s+\d+\s*(;.*)?', sl)
    if m_case:
        current_case_name = m_case.group(1).lstrip(';\t ') if m_case.group(1) else ""
        
    m_dia = re.match(r'^\s*PRINTFORMW\s*「(.*)」', sl)
    if m_dia:
        dia = m_dia.group(1)
        reasons = []
        
        # 1. Action/command repetitions
        for pat in ['にいこー☆', '服を着たまま', '服の上から', '機械を当て', 'オムツ', '破かれちゃう', 
                    '繋がるなんて', '繋がるの……', 'されるの……', 'されるなんて', 'するのね', '揉まれちゃう', 
                    '突かれるなんて', '抱き合って', '見つめ合って', '見つめ合いながら', '見つめ合い',
                    'お掃除もお洗濯も', '素材探し', 'お散歩にいこー', '学食でお昼ご飯', '遊びにいこー', 'デートにいこー',
                    'ゲーセンにいこー', 'スパンキングね', '羞恥に染まる', 'お風呂場は', '制服がはだけて',
                    '制服の生地が', 'キスするの、', 'キスされるの', 'お口でお世話するのね', '同時に繋がるなんて',
                    '優しく撫でられるの', '優しく愛撫されるたびに', '腰を動かされるの', '挿入されるなんて',
                    'スキンシップね', 'まったりしよ', 'お薬の調合', '愛の調合レシピ', '髪を梳いてくれるの',
                    '優しく頭を撫でられるたびに', 'デート服', 'デートの時間は', '機械を当てられるの',
                    'お尻を優しく揉まれちゃうの', '服が破かれちゃうの']:
            if pat in dia:
                reasons.append(pat)
                
        # 2. Check if current_case_name is repeated in dialogue
        if current_case_name:
            c_clean = re.sub(r'\(.*?\)|（.*?）', '', current_case_name).strip()
            c_subs = [c_clean, c_clean.replace('する', ''), c_clean.replace('に行く', ''), c_clean.replace('プレイ', ''), c_clean.replace('させる', '')]
            for sub in c_subs:
                if len(sub) >= 2 and sub in dia and sub not in ['愛撫', 'キス', 'フェラ']:
                    if sub not in reasons:
                        reasons.append(f'CMD:{sub}')
                    break
                    
        if reasons:
            targets.append((idx, current_func, current_case_name, dia, reasons, line))

print(f"Total targets found: {len(targets)}")
with open('scratch/char66_rewrite_targets.txt', 'w', encoding='utf-8') as out:
    for idx, func, cname, dia, r, raw in targets:
        out.write(f"L{idx:>5} [{func} | {cname}] ({', '.join(r)}):\n   {dia}\n")

for idx, func, cname, dia, r, raw in targets[:40]:
    print(f"L{idx:>5} [{cname}]: {dia[:45]} | {r}")

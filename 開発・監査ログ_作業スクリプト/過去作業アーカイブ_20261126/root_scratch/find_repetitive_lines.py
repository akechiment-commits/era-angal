# -*- coding: utf-8 -*-
import re

with open('scratch/all_assi_dialogues_k66.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

suspicious = []
for l in lines:
    txt = l.strip()
    parts = txt.split(':', 1)
    meta = parts[0]
    dia = parts[1].strip() if len(parts) > 1 else ''
    
    m = re.search(r';(.*?)\s+L\s*(\d+)', meta)
    if not m:
        continue
    cname = m.group(1).strip()
    lnum = int(m.group(2))
    
    reasons = []
    clean_cname = re.sub(r'\(.*?\)|（.*?）', '', cname).strip()
    sub_candidates = [clean_cname, 
                      clean_cname.replace('する', ''), 
                      clean_cname.replace('に行く', ''), 
                      clean_cname.replace('プレイ', ''),
                      clean_cname.replace('させる', ''),
                      clean_cname.replace('強制', ''),
                      clean_cname.replace('される', '')]
    for sub in sub_candidates:
        if len(sub) >= 2 and sub in dia:
            # ignore very common short words like 愛撫, キス, フェラ if natural, but flag them anyway
            reasons.append(f'Contains command substring "{sub}"')
            break
            
    for pat in ['にいこー☆', '服を着たまま', '服の上から', '機械を当て', 'オムツ', '破かれちゃう', '繋がるなんて', '繋がるの……', 'されるの……', 'されるなんて', 'するのね', '揉まれちゃう', '突かれるなんて', '抱き合って', '見つめ合って', '見つめ合いながら']:
        if pat in dia:
            reasons.append(f'Pattern "{pat}"')
            break

    if reasons:
        suspicious.append((lnum, cname, dia, reasons))

print(f"Total suspicious lines: {len(suspicious)}")
with open('scratch/suspicious_repetitive_lines.txt', 'w', encoding='utf-8') as out:
    for lnum, cname, dia, r in suspicious:
        out.write(f"L{lnum:>5} [{cname}]: {dia} (REASONS: {', '.join(r)})\n")

for lnum, cname, dia, r in suspicious[:35]:
    print(f"L{lnum:>5} [{cname}]: {dia[:45]} | {r}")

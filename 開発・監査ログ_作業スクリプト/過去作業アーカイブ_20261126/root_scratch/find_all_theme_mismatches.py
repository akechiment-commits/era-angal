# -*- coding: utf-8 -*-
"""
Scan all 157 dialogue samples to identify exact discrepancies between
the command name (from TRAIN.CSV) and the dialogue content.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/all_157_dialogue_samples.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('CASE ')

mismatches = []

for e in entries[1:]:
    lines = e.strip().splitlines()
    header = lines[0] # e.g. "  0: [愛撫]"
    cid = int(header.split(':')[0].strip())
    cname = header.split('[')[1].rstrip(']')
    samples = [l.strip() for l in lines[1:]]
    full_sample_text = ' '.join(samples)
    
    # Analyze mismatches by comparing cname keywords with sample text
    # 1. CASE 65: 胸合わせ -> mentions "入れる側", "抱く", "犯す"
    if cid == 65 and any(w in full_sample_text for w in ['入れる側', '抱く', '押し倒す']):
        mismatches.append((cid, cname, "【コマンドズレ】『胸合わせ』なのに『助手を犯させる』内容になっている", samples[0][:50]))
        
    # 2. CASE 72: サラシ -> mentions "器具", "塞ぐ", "頭がついてきません"
    elif cid == 72 and not any(w in full_sample_text for w in ['サラシ', '晒し', '巻', '胸']):
        mismatches.append((cid, cname, "【コマンドズレ】『サラシ』なのに晒しを巻く描写がない", samples[0][:50]))

    # 3. CASE 73: スク水プレイ -> mentions "制服", "学校の帰り", "教室"
    elif cid == 73 and any(w in full_sample_text for w in ['制服', '学校の帰り', '放課後']):
        mismatches.append((cid, cname, "【コマンドズレ】『スク水プレイ』なのに『制服プレイ』内容になっている", samples[0][:50]))

    # 4. CASE 89: 女体盛り -> mentions "洗われる", "石鹸", "泡", "背中を流す"
    elif cid == 89 and any(w in full_sample_text for w in ['洗', '石鹸', '泡', '背中']):
        mismatches.append((cid, cname, "【コマンドズレ】『女体盛り』なのに『体を洗う』内容になっている", samples[0][:50]))

    # 5. CASE 70: 罵倒
    elif cid == 70:
        # Check what is written in CASE 70
        pass

    # 6. CASE 87: 岩清水
    elif cid == 87:
        pass

    # 7. CASE 88: 乱れ牡丹
    elif cid == 88:
        pass

# Check all 60-99 and 180-210 specifically to see raw content
with open('scratch/inspect_suspicious_blocks.txt', 'w', encoding='utf-8') as f:
    for e in entries[1:]:
        header = e.strip().splitlines()[0]
        cid = int(header.split(':')[0].strip())
        if (60 <= cid <= 90) or (180 <= cid <= 210):
            f.write(e + "\n\n")

print(f"Known critical mismatches detected: {len(mismatches)}")
for m in mismatches:
    print(f"CASE {m[0]:3d} [{m[1]}]: {m[2]}")

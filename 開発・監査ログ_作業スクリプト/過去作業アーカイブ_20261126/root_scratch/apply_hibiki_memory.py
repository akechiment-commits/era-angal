# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: KOJO_MEMORY_ERASE_K71 適用スクリプト (新設口上完全完成)
"""
import glob
import re

memory_body = """@KOJO_MEMORY_ERASE_K71
; ITEM:98 使用時に呼ばれる。
; 呼び出し時点では消去前の素質（親愛・恋慕・恋人・淫乱・服従・隷属・反発等）が保持されている。
; 出力する場合は RETURN 1、記憶消去のみの場合は RETURN 0 を返す。
;=========================================================
;--- 親愛・相愛 ---
IF TALENT:TARGET:88 || TALENT:TARGET:89
	PRINTFORMW 「……転校生くん……？ なんで……泣いてるっちか……？ うちのこと、忘れてほしいっちか……？ ……やだ……っ、君との思い出、忘れたくないっちよ……！」
	RETURN 1
;--- 恋慕・恋人 ---
ELSEIF TALENT:TARGET:85 || TALENT:TARGET:153
	PRINTFORMW 「頭が……ぼーっとしてきたっち……。転校生くん……うち、君の名前……忘れちゃったり、しないっちよね……？」
	RETURN 1
;--- 服従・隷属 ---
ELSEIF TALENT:TARGET:74 || TALENT:TARGET:75
	PRINTFORMW 「……はい、ご主人様……。言われた通り、綺麗さっぱり忘れます……でも、この胸の痛みだけは……残っちゃいそうだっち……」
	RETURN 1
;--- 淫乱 ---
ELSEIF TALENT:TARGET:76
	PRINTFORMW 「あは……っ、頭の中がまっさらになっていくっち……。でも、体に染み付いた君の温もりは……消せないっちよ……♪」
	RETURN 1
;--- 反発Lv3 ---
ELSEIF MARK:TARGET:3 >= 3
	PRINTFORMW 「……ふん、記憶を消してやり直す気？ 都合がいいっちね……でも、あんたのことだけは……絶対に許さないから……」
	RETURN 1
;--- その他・通常 ---
ELSE
	PRINTFORMW 「ん……っ、なんだか頭がふらふらするっち……。うち……ここで、何をしてたんだっち……？」
	RETURN 1
ENDIF"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

start_idx = None

for i, line in enumerate(lines):
    if line.startswith('@KOJO_MEMORY_ERASE_K71'):
        start_idx = i
        break

print(f"start_idx: {start_idx} (Line {start_idx+1})")

if start_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in memory_body.split('\n')]

# 重複チェック
new_dialogues = []
for l in memory_body.split('\n'):
    m = re.search(r'PRINTFORMW? 「(.*?)」', l)
    if m:
        new_dialogues.append(m.group(1))

print(f"Total new dialogues: {len(new_dialogues)}")

all_other_dialogues = set()
for path in glob.glob('ERB/CHAR/CHAR_*_新設.ERB'):
    if 'CHAR_71' in path:
        continue
    with open(path, 'r', encoding='cp932', errors='ignore') as f:
        for line in f:
            m = re.search(r'PRINTFORMW? 「(.*?)」', line)
            if m:
                all_other_dialogues.add(m.group(1))

dupes = [d for d in new_dialogues if d in all_other_dialogues]
if dupes:
    print(f"WARNING: Found {len(dupes)} duplicate dialogues!")
    for d in dupes:
        print("  DUPE:", d)
    raise Exception("Duplication detected!")
else:
    print("Overlap check passed: 0 duplicate dialogues with other characters!")

for d in new_dialogues:
    if '~' in d:
        raise Exception(f"Found ASCII tilde in dialogue: {d}")
print("Tilde check passed: 0 ASCII tildes!")

with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(new_lines)

print("Successfully written to", target_file)

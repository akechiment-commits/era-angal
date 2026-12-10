# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: KOJO_ASSI_COM_K71 適用スクリプト (主要コマンドスリム化)
"""
import glob
import re

assi_com_body = """@KOJO_ASSI_COM_K71
CALL AITE_YOBI, 71, ASSI
LOCALS '= @"%RESULTS%"
SELECTCASE SELECTCOM
	CASE 0	;愛撫
		; 愛撫される側
		IF ABL:9 <= 2
			PRINTFORMW 「ちょ、ちょっと待って……っ！ %LOCALS%に触られるの、なんだか変な感じだっち……！」
			PRINTFORMW 「ふぇ……っ、同性同士なのに、そんなに優しく触られたらドキドキしちゃうっちよ……」
		ELSE
			PRINTFORMW 「ふふっ、%LOCALS%の手つき、すっごく上手だっちね……んぅ、気持ちいいっち♪」
			PRINTFORMW 「えへへ、女の子同士のスキンシップも悪くないっちね……もっと触っていいっちよ♪」
		ENDIF
	CASE 1	;クンニ
		; 舐められる側
		IF ABL:9 <= 2
			PRINTFORMW 「ひゃぅっ……！？ %LOCALS%、そこはダメだっち……っ！ 恥ずかしすぎるっちよ……！」
			PRINTFORMW 「うぅ……っ、見ないで……っ。水泳部なのに、こんなに濡れちゃってるの……っ」
		ELSE
			PRINTFORMW 「あんっ……♪ %LOCALS%の舌遣い、すっごく熱いっち……奥までビリビリきちゃうっち……♪」
			PRINTFORMW 「ふふっ、女の子同士だからって油断できないっちね……溶けちゃいそうだっち……♪」
		ENDIF
	CASE 4	;フェラ
		IF ABL:9 <= 2
			PRINTFORMW 「えっ、うちが%LOCALS%にするっちか……！？ う、うまくできるか分からないっちよ……」
		ELSE
			PRINTFORMW 「ふふっ、手取り足取り可愛がってあげるっち♪ じっとしててっちね？」
		ENDIF
	CASE 5	;胸愛撫
		; 揉まれる側
		IF ABL:9 <= 2
			PRINTFORMW 「ひゃぅっ！？ %LOCALS%、うちの胸揉まないでっち……っ！ 水泳部だから筋肉質だっちよ……！？」
			PRINTFORMW 「うぅ……っ、女の子の手って柔らかくて……なんだか落ち着かないっち……」
		ELSE
			PRINTFORMW 「んんっ……♪ %LOCALS%の指、すごく繊細で……胸の先がツンって尖っちゃうっち……♪」
			PRINTFORMW 「ふふっ、揉み心地はどうっちか？ 好きなだけ可愛がってくれていいっちよ♪」
		ENDIF
	CASE 6	;キス
		IF ABL:9 <= 2
			PRINTFORMW 「んむ……っ！？ %LOCALS%、急にキスなんて……っ！ 息が止まるかと思ったっち……！」
			PRINTFORMW 「ふぁ……っ、女の子同士でキスなんて……恥ずかしくて顔から火が出そうだっちよ……」
		ELSE
			PRINTFORMW 「ん……ちゅっ……♪ %LOCALS%の唇、柔らかくて甘いっちね……もう一回、んむ……♪」
			PRINTFORMW 「ふふっ、息を合わせて……深いキス、しちゃおうっち♪ んっ……ちゅ……♪」
		ENDIF
	CASE 8	;指挿入
		IF ABL:9 <= 2
			PRINTFORMW 「んぁっ……！ 指、入ってきてるっち……っ。%LOCALS%、優しくしてっちね……っ」
		ELSE
			PRINTFORMW 「あんっ……♪ %LOCALS%の指、うちの奥をかき回して……たまんないっち……♪」
		ENDIF
	CASE 20	;正常位
		PRINTFORMW 「んっ……ふふ、息を合わせて……一緒に気持ちよくなろうっちね♪」
	CASE 21	;後背位
		PRINTFORMW 「後ろから抱きつかれると、ドキドキが止まらないっち……っ」
	CASE 24	;対面座位
		PRINTFORMW 「ぎゅーって抱き合いながら繋がるの、すごくあったかいっちね……♪」
	CASE 30	;手コキ
		PRINTFORMW 「ふふっ、うちの手で気持ちよくしてあげるっち！ 任せてっちね♪」
	CASE 31	;フェラチオ
		PRINTFORMW 「んむ……っ、ちゅ……♪ いっぱい愛してあげるっちね♪」
	CASE 32	;パイズリ
		PRINTFORMW 「うちの胸で挟んであげるっち！ えへへ、気持ちいいっちか～？」
	CASE 33	;素股
		PRINTFORMW 「擦れ合うたびにドキドキするっち……あったかいっちね♪」
	CASE 34	;騎乗位
		PRINTFORMW 「ふふん、お姉さんなうちがリードしてあげるっち！ ついてきてっちね♪」
	CASE 61	;クンニ強制
		PRINTFORMW 「ん……っ、綺麗にしてあげるっちね……ちゅる……っ♪」
	CASE 69	;シックスナイン
		PRINTFORMW 「あはっ、お互い同時にイジり合うなんて……刺激的すぎるっち……♪」
	CASE 80	;イチャイチャ
		PRINTFORMW 「えへへ、一緒にゴロゴロするの楽しいっちね！ ぎゅーってハグだっち♪」
	CASE 191	;手コキ（受け）
		PRINTFORMW 「んっ……優しく包み込んでくれて、ありがとっち♪」
	CASEELSE
		IF ABL:9 <= 2
			PRINTFORMW 「わっ、ちょっと待ってっち！ ドキドキして落ち着かないっちよ……！」
		ELSE
			PRINTFORMW 「ふふっ、%LOCALS%となら何でも楽しめそうだっちね♪ もっといこうっち！」
		ENDIF
ENDSELECT
RETURN 0"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

start_idx = None
end_idx = None

for i, line in enumerate(lines):
    if line.startswith('@KOJO_ASSI_COM_K71'):
        start_idx = i
    if start_idx is not None and i > start_idx:
        if line.startswith('@KOJO_HATED_REFUSAL_K71'):
            end_idx = i
            break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in assi_com_body.split('\n')] + ['\n\n'] + lines[end_idx:]

# 重複チェック
new_dialogues = []
for l in assi_com_body.split('\n'):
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

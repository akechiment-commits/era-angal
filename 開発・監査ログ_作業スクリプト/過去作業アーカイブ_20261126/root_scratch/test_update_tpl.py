# -*- coding: utf-8 -*-
import re

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

# 1. KOJO_CASINO_SACRIFICE_K1
# line 70 (index 69): remove RETURN 0
# line 418-419 (index 417-418): remove comment and RETURN 0
# line 449 (index 448): replace RETURN 0 with RETURN 1

# Let's do structured search and replace on text
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as f:
    content = f.read()

# Replace Casino line 70
target_cas1 = '@KOJO_CASINO_SACRIFICE_K1, ARG\n; 意（共通）: 段階が進むほど台詞は短く、自暴自棄に。支配人・観客への反応と、あなたへの反応を混ぜる。\nRETURN 0\n'
assert target_cas1 in content, 'Casino target 1 not found'
content = content.replace(target_cas1, '@KOJO_CASINO_SACRIFICE_K1, ARG\n; 意（共通）: 段階が進むほど台詞は短く、自暴自棄に。支配人・観客への反応と、あなたへの反応を混ぜる。\n')

# Replace Casino line 418-419
target_cas2 = '; 執筆の間は下の RETURN 0 で無効化する。執筆する時は RETURN 0 を外すこと。\nRETURN 0\n'
assert target_cas2 in content, 'Casino target 2 not found'
content = content.replace(target_cas2, '')

# Replace Casino tail RETURN 0
target_cas3 = '	PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 0\n'
assert target_cas3 in content, 'Casino target 3 not found'
content = content.replace(target_cas3, '	PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 1\n')

# Replace KOJO_FAINT tail
target_faint = '		PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 0\n\n;=========================================================\n; 第5節'
assert target_faint in content, 'Faint target not found'
content = content.replace(target_faint, '		PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 1\n\n;=========================================================\n; 第5節')

# Replace KOJO_CLUB
target_club_start = '@KOJO_CLUB_K1\n;--- 運動系 (TFLAG:82 == 0) ---\n; 意: 一緒に汗を流す。部活と、運動の得意・不得意などの素が出る。本人の感情＋一緒のことへの反応の二重項で書くと自然。\n; 意（共通）: それぞれの感情に、あなたと一緒のことへの反応を重ねて書くと自然。（地の文）枠は CSTR:25 と種別の対応で事前判定すること。\nRETURN 0\nIF TFLAG:82 == 0'
assert target_club_start in content, 'Club start target not found'
content = content.replace(target_club_start, '@KOJO_CLUB_K1\n;--- 運動系 (TFLAG:82 == 0) ---\n; 意: 一緒に汗を流す。部活と、運動の得意・不得意などの素が出る。本人の感情＋一緒のことへの反応の二重項で書くと自然。\n; 意（共通）: それぞれの感情に、あなたと一緒のことへの反応を重ねて書くと自然。（地の文）枠は CSTR:25 と種別の対応で事前判定すること。\nIF TFLAG:82 == 0')

# Remove RETURN 0 in club blocks
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\nENDIF\n\n;--- 表現系', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nENDIF\n\n;--- 表現系')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\nENDIF\n\n;--- 知性系', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nENDIF\n\n;--- 知性系')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\nENDIF\n\n;--- 格闘系', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nENDIF\n\n;--- 格闘系')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\nENDIF\n\n;--- 特殊系', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nENDIF\n\n;--- 特殊系')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\nENDIF\n\nRETURN 0\n\n;=========================================================\n; 第6節', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nENDIF\n\nRETURN 1\n\n;=========================================================\n; 第6節')

# Replace KOJO_TAIKI
target_taiki = '@KOJO_TAIKI_K1\n; 意: 待機の呑気な一言。その子の日常の素が出る場所。トーンは静かに、何気ない範囲で。\nRETURN 0\nTFLAG:120 = 1'
assert target_taiki in content, 'Taiki start not found'
content = content.replace(target_taiki, '@KOJO_TAIKI_K1\n; 意: 待機の呑気な一言。その子の日常の素が出る場所。トーンは静かに、何気ない範囲で。\nTFLAG:120 = 1')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n;---------------------------------------------------------\n; 押し倒され口上', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n;---------------------------------------------------------\n; 押し倒され口上')

# Replace KOJO_PUSH_OVER_1 tail
target_push = '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n;---------------------------------------------------------\n; コマンドイベント口上'
assert target_push in content, 'Push over tail not found'
content = content.replace(target_push, '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n;---------------------------------------------------------\n; コマンドイベント口上')

# Replace COUNTER_KOJO_K1
target_cnt = '@COUNTER_KOJO_K1\n; 意: 彼女主導で、あなたが彼女の与える刺激に耐え切れず気絶0になり、\n;  逆イベントとして呼ばれる（例: 彼女のサドッ気Lv5以上、かつあなた絶頂\n;  数1000以上、またはあなた恐怖100以上）。その際、あなたに『弱み』が付く。\n; 意: あなたのモノにする瞬間の、主導する側の彼女の台詞。余裕と支配の高揚で書く。\nRETURN 0\nIF TALENT:153 || TALENT:85'
assert target_cnt in content, 'Counter start not found'
content = content.replace(target_cnt, '@COUNTER_KOJO_K1\n; 意: 彼女主導で、あなたが彼女の与える刺激に耐え切れず気絶0になり、\n;  逆イベントとして呼ばれる（例: 彼女のサドッ気Lv5以上、かつあなた絶頂\n;  数1000以上、またはあなた恐怖100以上）。その際、あなたに『弱み』が付く。\n; 意: あなたのモノにする瞬間の、主導する側の彼女の台詞。余裕と支配の高揚で書く。\nIF TALENT:153 || TALENT:85')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n;---------------------------------------------------------\n; 撮影ビデオを一緒に鑑賞', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n;---------------------------------------------------------\n; 撮影ビデオを一緒に鑑賞')

# Replace LOOK_VIDEO_KOJO_K1
target_vid = '@LOOK_VIDEO_KOJO_K1\n; 意: 愛の撮影ビデオを一緒に見る場面。羞恥。関係が深いほど開き直る。\n; 意: P:12 に、一緒に見る撮影ビデオ（1〜10、FLAG:31〜40 に対応）が入っている。\n;  ビデオごとに書く場合は P:12 で分岐できるが、通常は汎用羞恥でよい。\nRETURN 0\nIF TALENT:153 || TALENT:85'
assert target_vid in content, 'Video start not found'
content = content.replace(target_vid, '@LOOK_VIDEO_KOJO_K1\n; 意: 愛の撮影ビデオを一緒に見る場面。羞恥。関係が深いほど開き直る。\n; 意: P:12 に、一緒に見る撮影ビデオ（1〜10、FLAG:31〜40 に対応）が入っている。\n;  ビデオごとに書く場合は P:12 で分岐できるが、通常は汎用羞恥でよい。\nIF TALENT:153 || TALENT:85')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n;---------------------------------------------------------\n; 昼食系の空枠パス', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n;---------------------------------------------------------\n; 昼食系の空枠パス')

# Replace KOJO_LUNCH_K1
target_lunch = '@KOJO_LUNCH_K1\n; 意: 昼食の呑気な会話。食べ物の好みなど、その子の日常が出る。\nRETURN 0\nIF TALENT:153 || TALENT:85'
assert target_lunch in content, 'Lunch start not found'
content = content.replace(target_lunch, '@KOJO_LUNCH_K1\n; 意: 昼食の呑気な会話。食べ物の好みなど、その子の日常が出る。\nIF TALENT:153 || TALENT:85')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n\n@KOJO_LUNCH_EXERCISE_K1', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n\n@KOJO_LUNCH_EXERCISE_K1')

# Replace KOJO_LUNCH_EXERCISE_K1
target_lex = '@KOJO_LUNCH_EXERCISE_K1\n; 意: 昼食後の運動での彼女らしさ。運動後の爽快感、昼食ならではの軽運動の呑気さで。\nRETURN 0\nIF TALENT:153 || TALENT:85'
assert target_lex in content, 'Lunch exercise start not found'
content = content.replace(target_lex, '@KOJO_LUNCH_EXERCISE_K1\n; 意: 昼食後の運動での彼女らしさ。運動後の爽快感、昼食ならではの軽運動の呑気さで。\nIF TALENT:153 || TALENT:85')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 0\n\n;---------------------------------------------------------\n; デートの相槌枠', '		PRINTFORMW 「」\n	ENDIF\nENDIF\nRETURN 1\n\n;---------------------------------------------------------\n; デートの相槌枠')

# Replace DATE_DATE_K1
target_date = '@DATE_DATE_K1\nRETURN 0\n\n;---------------------------------------------------------\n; コスチューム表示'
assert target_date in content, 'Date target not found'
date_replacement = '''@DATE_DATE_K1
; デート出発口上
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「」
	ELSEIF A == 1
		PRINTFORMW 「」
	ELSE
		PRINTFORMW 「」
	ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; コスチューム表示'''
content = content.replace(target_date, date_replacement)

# Replace COSTUME_SHOW_K1
target_cshow = '@COSTUME_SHOW_K1\n; 意: 衣装変更後の着替え台詞と照れ。衣装の種類は地の文にある前提で、本人の気持。\nRETURN 0\nPRINTFORML \nRETURN 1'
assert target_cshow in content, 'Costume show not found'
content = content.replace(target_cshow, '@COSTUME_SHOW_K1\n; 意: 衣装変更後の着替え台詞と照れ。衣装の種類は地の文にある前提で、本人の気持。\nPRINTFORMW 「」\nRETURN 1')

# Replace COSTUME_PLAY_SHOW_K1
target_cpshow = '@COSTUME_PLAY_SHOW_K1\n; 意: 助手・パートナーのコスプレ披露。衣装を着たままの着替えや照れ。\n; 表示後 RETURN 1 を返すと（戻り値で共通表示と排他制御される）。\nRETURN 0\nPRINTFORML \nRETURN 1'
assert target_cpshow in content, 'Costume play show not found'
content = content.replace(target_cpshow, '@COSTUME_PLAY_SHOW_K1\n; 意: 助手・パートナーのコスプレ披露。衣装を着たままの着替えや照れ。\n; 表示後 RETURN 1 を返すと（戻り値で共通表示と排他制御される）。\nPRINTFORMW 「」\nRETURN 1')

# Replace KOJO_DECK_BATTLE_K1
target_deck = '@KOJO_DECK_BATTLE_K1, ARG\n; 意: デッキバトル中の台詞。相手への牽制、優勢・劣勢での感情。\nRETURN 0\nSELECTCASE ARG'
assert target_deck in content, 'Deck battle start not found'
content = content.replace(target_deck, '@KOJO_DECK_BATTLE_K1, ARG\n; 意: デッキバトル中の台詞。相手への牽制、優勢・劣勢での感情。\nSELECTCASE ARG')
content = content.replace('		PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 0\n\n;=========================================================\n; 第8節', '		PRINTFORMW 「」\n	ENDIF\nENDSELECT\nRETURN 1\n\n;=========================================================\n; 第8節')

# 2. Replace Part 13
with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'r', encoding='cp932') as f:
    k69_text = f.read()

p13_start = k69_text.find(';=========================================================\n; Part 13:')
p13_k69 = k69_text[p13_start:]

# Transform to K1 template
p13_tpl = p13_k69.replace('_K69', '_K1')
p13_tpl = re.sub(r'PRINTFORMW\s+「[^」]*」', 'PRINTFORMW 「」', p13_tpl)
p13_tpl = re.sub(r'PRINTFORML\s+「[^」]*」', 'PRINTFORML 「」', p13_tpl)

# Target Part 13 in content
tpl_p13_start = content.find(';=========================================================\n; Part 13:')
assert tpl_p13_start != -1, 'Template Part 13 start not found'

content = content[:tpl_p13_start] + p13_tpl

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'wb') as f:
    f.write(content.encode('cp932'))

print('Successfully updated KOUJO_TEMPLATE_新設場面編.ERB')

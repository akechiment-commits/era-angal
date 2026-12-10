# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

# 冒頭の RETURN 0 を削除
old_header = '''@SELF_KOJO_ADD_K69
; 各キャラの独立ファイル CHAR_05_名前_新設.ERB 内の @SELF_KOJO_ADD_K{n} に
; 実装方式（2026-10-29変更）: 既存の SELF_KOJO_K には組み込まない。
; 各キャラの独立ファイル CHAR_NN_名前_新設.ERB 内の @SELF_KOJO_ADD_K{n} に
; この分岐一式を置き、EVENT_K の @SELF_KOJO が対象IDを振り分けて呼ぶ。
; ◆書き方（共通）: 目覚め・出来事への本人の本格的な反応はこの本編側に書く。前口上を書いた場合は、その続きとして自然に繋がる内容に。

;--- 朝イベント: 朝キス (TFLAG:13 == 19) ---
; ▼ 眠っている主人公を起こす彼女の台詞（彼女は起きている側。主人公が目覚める側）。
; ◆書き方: 目覚めた直後の本人の台詞。深い関係側は甘えと幸福、恋慕のみ側は照れと勇気が軸。前口上と内容を重複させない。
; ▼発生条件: [恋慕]必須（EVENT_MORNING）。分岐は 相愛・親愛／恋人／淫乱／恋慕のみ
RETURN 0
IF TFLAG:13 == 19'''

new_header = '''@SELF_KOJO_ADD_K69
; 各キャラの独立ファイル CHAR_05_名前_新設.ERB 内の @SELF_KOJO_ADD_K{n} に
; 実装方式（2026-10-29変更）: 既存の SELF_KOJO_K には組み込まない。
; 各キャラの独立ファイル CHAR_NN_名前_新設.ERB 内の @SELF_KOJO_ADD_K{n} に
; この分岐一式を置き、EVENT_K の @SELF_KOJO が対象IDを振り分けて呼ぶ。
; ◆書き方（共通）: 目覚め・出来事への本人の本格的な反応はこの本編側に書く。前口上を書いた場合は、その続きとして自然に繋がる内容に。

;--- 朝イベント: 朝キス (TFLAG:13 == 19) ---
; ▼ 眠っている主人公を起こす彼女の台詞（彼女は起きている側。主人公が目覚める側）。
; ◆書き方: 目覚めた直後の本人の台詞。深い関係側は甘えと幸福、恋慕のみ側は照れと勇気が軸。前口上と内容を重複させない。
; ▼発生条件: [恋慕]必須（EVENT_MORNING）。分岐は 相愛・親愛／恋人／淫乱／恋慕のみ
IF TFLAG:13 == 19'''

assert old_header in text, 'old_header not found'
text = text.replace(old_header, new_header)

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'w', encoding='cp932', newline='\r\n') as f:
    f.write(text)

print('Successfully removed early RETURN 0 in SELF_KOJO_ADD_K69!')

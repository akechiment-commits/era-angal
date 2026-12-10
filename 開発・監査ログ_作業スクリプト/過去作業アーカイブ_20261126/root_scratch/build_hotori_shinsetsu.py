# -*- coding: utf-8 -*-
import os

header = """;---------------------------------------------------------
; 鳳学園 新設場面編口上ファイル（独立ファイル）
; [神無月ほとり] NO:70
; KOUJO_TEMPLATE_新設場面編.ERB から生成。既存 CHAR ファイルとは独立しており、
; 台詞はすべて執筆済み（実口上）。SELF_KOJO_ADD は EVENT_K の @SELF_KOJO から
; 対象IDのとき振り分けて呼ばれる。
;---------------------------------------------------------


;---------------------------------------------------------
; 【執筆の作法】執筆前に必ず読むこと
; ・視点（誰が誰に何をするか）は、コマンドの字面だけで決めない。
;   必ず TRAIN_MESSAGE の地の文と、（各_COMファイル内の）;【視点】注釈で確認。
;   名前と視点が逆になるコマンド（例: COM4 クンニは女性側が愛撫を受ける側）。
; ・台詞は「その瞬間に本人が実際に口にする言葉」。
;   場面の前提（何分経ったか等）を台詞の中で説明しない。違いは本人の態度や言い回しで出す。
; ・（…）の心の声は多用しない。使用頻度はキャラの性格から決める（目安: 全体台詞の1%）。
;   声に出せない場面（気絶や絶頂直前・拘束・口塞ぎ）以外は、言葉として喋らせる。
; ・台詞の中にゲームの仕組みの言葉（好感度・パラメータ・素質・経験値・モード・刻印等）を出さない。
; ・使用可能文字は CP932 の範囲内（長音は ― U+2015、〜 は波ダッシュ、ハート記号はCP932に無いため不可）。
; ・関数冒頭の RETURN 0 は解除。実口上を書き下ろす。
;---------------------------------------------------------
"""

# Read all parts
with open('scratch/part1_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part1 = f.read().strip()

with open('scratch/part2_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part2 = f.read().strip()

with open('scratch/part3a_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part3a = f.read().strip()

with open('scratch/part3b_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part3b = f.read().strip()

with open('scratch/part4_5_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part4_5 = f.read().strip()

with open('scratch/part6_hotori_utf8.txt', 'r', encoding='utf-8') as f:
    part6 = f.read().strip()

# Assemble full ERB content
full_erb = f"""{header}

{part1}


{part2}


{part3a}

{part3b}


{part4_5}


{part6}
"""

# Normalize newlines to CRLF
full_erb_crlf = full_erb.replace('\r\n', '\n').replace('\n', '\r\n')

# Encode to CP932
encoded_bytes = full_erb_crlf.encode('cp932')

# Write to target file
target_path = 'ERB/CHAR/CHAR_70_神無月ほとり_新設.ERB'
with open(target_path, 'wb') as f:
    f.write(encoded_bytes)

print(f'Successfully built {target_path} ({len(encoded_bytes)} bytes)')

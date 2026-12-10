# -*- coding: utf-8 -*-
import sys

# ==========================================
# 1. Update CHAR_01 (三善かなえ)
# ==========================================
file1 = 'ERB/CHAR/CHAR_01_三善かなえ_新設.ERB'
with open(file1, 'r', encoding='cp932') as f:
    lines1 = f.readlines()

# Replace COM section in CHAR_01
idx_com1_start = -1
idx_com1_end = -1
for i, l in enumerate(lines1):
    if l.startswith('@KOJO_HATED_COM_K1'):
        idx_com1_start = i
    if l.startswith('@KOJO_HATED_PARTNER_K1'):
        idx_com1_end = i
        break

assert idx_com1_start != -1 and idx_com1_end != -1, "CHAR_01 COM section bounds not found"

com1_lines = [
    "@KOJO_HATED_COM_K1\n",
    "SELECTCASE SELECTCOM\n",
    "\tCASE 0\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(0)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、…………！？　ち、違います……っ、こんなの……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………やめて……っ、からだが勝手に……っ、うそ……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「触らないで……っ、気持ち悪いのに……なんで、こんな……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「触らないでください。……あなたの手が触れるたび、虫酸が走るんです」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………やめて……っ！　気安く触らないで、今すぐ手を離して……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすればいいでしょう。……ですが、私の心までは届きません」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 301\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……私に話しかけないでください。用がないなら、お引き取りを」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「あなたの声を聞くと、耳障りなんです。……本気です」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……雑談？　……あなたに、話す言葉などありません」\n",
    "\t\tENDIF\n",
    "\tCASE 303\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……っ！　触らないでください。……汚らわしいのは、あなたの方です」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「近寄らないで。……あなたの半径一メートルは、立ち入り禁止区域です」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……触れた箇所、切り落としたくなります。……冗談ではありません、本気です」\n",
    "\t\tENDIF\n",
    "\tCASE 311\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「甘い言葉なんて、反吐が出ますね。……私には、毒にしか聞こえません」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「……黙ってください。……その口は、嘘しか吐けないのですか」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「口説いているつもりですか。……あなたには、呆れるばかりです」\n",
    "\t\tENDIF\n",
    "\tCASE 1\t;クンニ\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(1)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、ん……っ……！？　やめ……っ、舐めないで……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、汚らわしいのに……っ、あ……っ、声が出ちゃう……っ……！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「なんで……っ、絶対に嫌なはずなのに……っ、あ、ひぃ……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「やめてください……っ！　そんなところ、舐めるなんて……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、恥ずかしいです、こんな……近寄らないで……っ」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすればいいでしょう。……ですが、絶対に許しません」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 5\t;胸愛撫\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(5)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、ん、ぁっ……！？　……っ、さ、触らないでって……言ってるのに……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、感じてなんかい、ません……っ！　なんで……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……っ、あなたの手なんて……っ……っ、感じてない……っ、感じてないのに……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「胸に触らないでください。……あなたの手は、冷たくて不快です」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、揉むな、と言っています……っ！　聞こえませんか」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすればいいでしょう。……感じるかどうかは、別ですが」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 8\t;指挿入れ\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(8)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ、くっ……っ、うご、動かさないで……っ……！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、やめ……っ、て……っ！　……っ、熱い……っ……！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「（……っ、一番嫌な相手なのに……っ、からだが……っ）……っ、あ……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「やめて……っ！　指なんか、入れないで……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、ここは私の領域です。……土足で踏み込まないで」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすればいいでしょう。……ですが、心まで届くと思わないで」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 4\t;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(4)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ……っ！？　口、で……やめ……っ！　なんで……こんな、熱く……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、嫌悪しかないのに……っ！　口を、離して……っ、からだが……勝手に……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……っ、ん……っ！　こんなの……っ、汚らわしいのに……っ、お願いですから、やめて……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……口を近づけないでください。……汚らわしいです。吐き気がします」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………そんなところに口をつけるなんて、正気とは思えません。……離れてください」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……軽蔑します。……どれだけ屈辱を与えようと、私の心までは穢せません」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 191\t;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(191)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ……っ！　扱かないで……っ！　なんで……っ、あなたの手で、こんな……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、うそ……っ、固く、なって……っ！？　見ないで……触らないでください……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……っ、く……っ！　憎いのに……っ、からだが、裏切るなんて……っ、やめて……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……触らないでください。……あなたの手でそこに触れられるだけで、虫酸が走ります」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………手をお引き取りください。……そんなことをされても、嫌悪が増すだけです」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……どれほど弄ばれようと、私の憎しみは変わりません。……手を離して」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASEELSE\t;その他のコマンド全般\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……何をしても、無駄です。……あなたへの評価は、地の底ですから」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「…………やめて、と言っても無駄なんでしょうね。……好きになさってください」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……好きにすればいいでしょう。……私は、壁の染みでも数えて待っています」\n",
    "\t\tENDIF\n",
    "ENDSELECT\n",
    "RETURN 1\n\n"
]

lines1 = lines1[:idx_com1_start] + com1_lines + lines1[idx_com1_end:]

# 12 line3s for CHAR_01
line3_map_1 = [
    "PRINTFORMW 「……っ、吐き気が……っ！　……っ、触らないで……っ！」\n",
    "PRINTFORMW 「……っ、汚らわしい……っ！　……今すぐ、拭き取ってください……っ！」\n",
    "PRINTFORMW 「……っ、こんな姿……っ！　……見ないでください……っ！」\n",
    "PRINTFORMW 「……朝から顔を見たくありませんでした。……用件だけどうぞ」\n",
    "PRINTFORMW 「……近寄らないでください。……私はここで待機しています」\n",
    "PRINTFORMW 「……これ以上の接触は拒否します。……離れてください」\n",
    "PRINTFORMW 「……っ！　触れないでください。……虫酸が走ります」\n",
    "PRINTFORMW 「…………っ！　……人の尊厳を、何だと思っているのですか……っ！」\n",
    "PRINTFORMW 「……何度脱がされようと、……軽蔑しかありません」\n",
    "PRINTFORMW 「…………っ！　……無理やり脱がすなんて、……恥を知ってください……っ！」\n",
    "PRINTFORMW 「……乱暴に脱がされて……、悔しいだけです……っ」\n",
    "PRINTFORMW 「……言う通りにするつもりはありません。……お引き取りを」\n"
]

# Upgrade 12 instances of RAND:2 in CHAR_01
count = 0
i = 0
while i < len(lines1):
    if lines1[i].strip() == 'A = RAND:2':
        lines1[i] = 'A = RAND:3\n'
        # find the ELSE corresponding to this IF
        # lines1[i+1] is IF A == 0
        # lines1[i+2] is line1
        # lines1[i+3] is ELSE
        assert lines1[i+1].strip() == 'IF A == 0', f"Unexpected line: {lines1[i+1]}"
        assert lines1[i+3].strip() == 'ELSE', f"Unexpected line: {lines1[i+3]}"
        lines1[i+3] = 'ELSEIF A == 1\n'
        # lines1[i+4] is line2
        # lines1[i+5] is ENDIF
        assert lines1[i+5].strip() == 'ENDIF', f"Unexpected line: {lines1[i+5]}"
        new_else = ['ELSE\n', line3_map_1[count]]
        lines1 = lines1[:i+5] + new_else + lines1[i+5:]
        count += 1
        i += 7
    else:
        i += 1

assert count == 12, f"Expected 12 RAND:2 in CHAR_01, got {count}"

text1_out = "".join(lines1).replace('\r\n', '\n').replace('\n', '\r\n')
with open(file1, 'wb') as f:
    f.write(text1_out.encode('cp932'))
print('SUCCESS_CHAR_01')


# ==========================================
# 2. Update CHAR_02 (北川ゆき)
# ==========================================
file2 = 'ERB/CHAR/CHAR_02_北川ゆき_新設.ERB'
with open(file2, 'r', encoding='cp932') as f:
    lines2 = f.readlines()

# Replace COM section in CHAR_02
idx_com2_start = -1
idx_com2_end = -1
for i, l in enumerate(lines2):
    if l.startswith('@KOJO_HATED_COM_K2'):
        idx_com2_start = i
    if l.startswith('@KOJO_HATED_PARTNER_K2'):
        idx_com2_end = i
        break

assert idx_com2_start != -1 and idx_com2_end != -1, "CHAR_02 COM section bounds not found"

com2_lines = [
    "@KOJO_HATED_COM_K2\n",
    "SELECTCASE SELECTCOM\n",
    "\tCASE 0\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(0)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ……っ……！？　な、ん……っ、センサーのバグ……っ！？」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………触るなって……言ってるのに……っ、からだが勝手に……っ……！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「嫌悪しかないのに……っ……なんで……っ、変な声……出ちゃうの……っ！？」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「触るな。……生理的嫌悪、理解できない？」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………やめてって言ってる。……手を離して」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすれば。……どうせ、何も感じないから」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 301\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……話しかけないで。用件なら、テキストで送って」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「アンタの声、ノイズにしかならない。……即ミュート」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……雑談？　……アンタと話すリソース、一ミリも残ってない」\n",
    "\t\tENDIF\n",
    "\tCASE 303\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……っ！　触るな。……害虫スプレー、どこ」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「近寄らないで。……アンタの接近、完全にセキュリティ侵害」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……触れられたところ、切り落としたい。……冗談じゃないから」\n",
    "\t\tENDIF\n",
    "\tCASE 311\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「甘い言葉？　……スパム以下。デフォで拒否」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「……黙って。……その口、嘘しか吐けないの？」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「口説いてるつもり？　……むしろマイナス評価」\n",
    "\t\tENDIF\n",
    "\tCASE 1\t;クンニ\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(1)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、ん、ひぃ……っ！？　やめ……っ、舐めるな……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、気持ち悪いのに……っ、あ……っ、勝手に……っ……！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「ふざけんな……っ、こんなの……っ、感じてない……っ、あ……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「やめて……っ！　そんなとこ舐めるなんて、変態……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、恥ずかしいって言ってんの……近寄らないで……っ」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすれば。……でも、絶対に許さないから」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 5\t;胸愛撫\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(5)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、ん、あ……っ……！？　……っ、触るな……っ……！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………感じてない……っ、感じてないから……っ！　……やめ……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「拒絶、突破されてるのに……っ、なんで……っ、からだ熱くなってんだよ……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「胸、触るな。……冷たくて不快」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………揉むなっつってんの。……聞こえないの？」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすれば。……感じるわけないから」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 8\t;指挿入れ\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(8)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ、くっ……指……っ、動かすな……っ……！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ……やめ……っ、ろ……っ！　……っ、熱い……っ……！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「（最悪……っ、アイツの指なのに……っ、気持ちいいとか……っ、ありえない……っ）……っ、あ……っ……！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「やめて……っ！　指なんか入れないで……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、ここは、わたしのテリトリー。……土足で踏み込んでくんな」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……好きにすれば。……心まで届くと思わないで」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 4\t;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(4)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、ぁ……っ！？　口……っ、やめろ……っ！　なんで……っ、バグってんの……っ！？」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、最悪……っ！　アンタの口なんかで……っ、脈打つな……っ、この……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……っ、んぐ……っ！　キモい……大嫌いなのに……っ、からだが……勝手に……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……口元近づけんな。……吐き気催す。即座にミュート」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………正気？　そんなとこ口つけるとか……汚物処理でもしてんの」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……マジで嫌悪しかないから。……さっさと離れろ」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASE 191\t;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）\n",
    "\t\tIF IS_HATED_FEELING_PLEASURE(191)\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……っ、あ……っ！　扱くな……っ！　アンタの手で……なんで、固くなってんだよ……っ！」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………っ、センサー誤作動……っ！　こんなの……感じてない、から……っ！」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……っ、く……っ！　触んな……っ、見んな……っ！　アンタなんか……大っ嫌いなのに……っ！」\n",
    "\t\t\tENDIF\n",
    "\t\tELSE\n",
    "\t\t\tA = RAND:3\n",
    "\t\t\tIF A == 0\n",
    "\t\t\t\tPRINTFORMW 「……手ェ離せ。……触られた箇所、即時除染したいんだけど」\n",
    "\t\t\tELSEIF A == 1\n",
    "\t\t\t\tPRINTFORMW 「…………アンタの手で扱かれても、殺意しか湧かないから」\n",
    "\t\t\tELSE\n",
    "\t\t\t\tPRINTFORMW 「……触んなって言ってんの。……鳥肌止まんない」\n",
    "\t\t\tENDIF\n",
    "\t\tENDIF\n",
    "\tCASEELSE\t;その他のコマンド全般\n",
    "\t\tA = RAND:3\n",
    "\t\tIF A == 0\n",
    "\t\t\tPRINTFORMW 「……何しても、無駄。……アンタへの評価、これ以上下がりようがないから」\n",
    "\t\tELSEIF A == 1\n",
    "\t\t\tPRINTFORMW 「…………やめろって言っても無駄なんでしょ。……勝手にすれば」\n",
    "\t\tELSE\n",
    "\t\t\tPRINTFORMW 「……好きにすれば。……わたしの心は、ログアウト済みだから」\n",
    "\t\tENDIF\n",
    "ENDSELECT\n",
    "RETURN 1\n\n"
]

lines2 = lines2[:idx_com2_start] + com2_lines + lines2[idx_com2_end:]

# 12 line3s for CHAR_02
line3_map_2 = [
    "PRINTFORMW 「……っ、吐き気する……っ！　……アンタなんか、大嫌い……っ」\n",
    "PRINTFORMW 「……っ、汚い……っ！　……さっさと拭いて、早く……っ！」\n",
    "PRINTFORMW 「……っ、こんなの……っ！　……見んな、あっち行け……っ！」\n",
    "PRINTFORMW 「……朝から視界に入ってくんな。……ログアウトして」\n",
    "PRINTFORMW 「……近づくな。……アンタの接近感知したら即ブロック」\n",
    "PRINTFORMW 「……これ以上の接触、完全拒否。……離れて」\n",
    "PRINTFORMW 「……っ！　触んな。……即時除染したいんだけど」\n",
    "PRINTFORMW 「…………っ！　……服剥ぐとか、……マジで最低……っ！」\n",
    "PRINTFORMW 「……何回脱がされても、……殺意しか湧かないから」\n",
    "PRINTFORMW 「…………っ！　……無理やり脱がすな……っ！　……消えろ……っ！」\n",
    "PRINTFORMW 「……力づくで脱がすとか……、サイテー……っ」\n",
    "PRINTFORMW 「……アンタの指図なんて聞くわけないじゃん。……消えて」\n"
]

# Upgrade 12 instances of RAND:2 in CHAR_02
count = 0
i = 0
while i < len(lines2):
    if lines2[i].strip() == 'A = RAND:2':
        lines2[i] = 'A = RAND:3\n'
        assert lines2[i+1].strip() == 'IF A == 0', f"Unexpected line: {lines2[i+1]}"
        assert lines2[i+3].strip() == 'ELSE', f"Unexpected line: {lines2[i+3]}"
        lines2[i+3] = 'ELSEIF A == 1\n'
        assert lines2[i+5].strip() == 'ENDIF', f"Unexpected line: {lines2[i+5]}"
        new_else = ['ELSE\n', line3_map_2[count]]
        lines2 = lines2[:i+5] + new_else + lines2[i+5:]
        count += 1
        i += 7
    else:
        i += 1

assert count == 12, f"Expected 12 RAND:2 in CHAR_02, got {count}"

text2_out = "".join(lines2).replace('\r\n', '\n').replace('\n', '\r\n')
with open(file2, 'wb') as f:
    f.write(text2_out.encode('cp932'))
print('SUCCESS_CHAR_02')

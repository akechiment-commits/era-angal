from pathlib import Path
import shutil
import re

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_casino_phase3plus_20261114'
LABEL = '@KOJO_CASINO_SACRIFICE_K35, ARG'

LINE_REPLACEMENTS = {
    3: [
        ('もうあんたの声が遠くなる……まだ、あたしを見捨てないでよ……', 'あんた、見てるなら返事してよ！　あたし、もう立ってるだけで精いっぱいなの……っ'),
        ('お腹が重い、体が動かない……あんた、来て……っ', 'みんなの声が近すぎる……あんたの声が聞きたい、どこにいるの！'),
        ('こわい……あたし、もう頑張れない……手を握ってて……', '見ないでって言いたいのに、あんたまで目をそらさないで……お願い、ここにいて！'),
        ('転校生……どこにいるの……？　あたし、もう、立ってられない……', '転校生、お願い……あたしをここから連れ出して！　足が震えて、うまく歩けないの……！'),
        ('やめて……っ、まだ何も終わってないのに、もう……', 'あんなに見られてるのに、平気なふりなんて無理よ……っ。転校生、返事して！'),
        ('誰か、お願い……あたしをここから出して……！', '誰も見ないで……転校生だけは、あたしを見失わないで……！'),
        ('あっ、だめ……頭が真っ白になる……！　あたし、こんな声……', '見られてるだけで、体が熱くなる……っ。いや、こんな自分を見られたくない！'),
        ('もう何も考えられない……っ、体が勝手に、ああ……！', '歓声が頭に響く……っ、あたしの体まで勝手に震えて、こんなの嫌よ！'),
        ('いや……まだ終わらないの……？　あたし、もう……っ', 'もっとって思いそうになる……違う！　あたしはこんなところで声を出したくないの！'),
        ('やだ……怖い……あたしをこんなところで、一人にしないで……', '見ないで！　あたしをこんな目で見ないでよ……っ、誰か止めて！'),
        ('いやっ、もうやめて……っ、あたし、息が……', 'もう足に力が入らない……っ、立たせないで、お願いだから……！'),
        ('助けて……あたし、こんなこと望んでないの……！', 'いや、声が震えて……っ。帰りたい、今すぐここから出してよ！'),
    ],
    4: [
        ('あんた、ここにいて……何も言わなくていいから、そばにいて……', 'あんた、ここにいるの？　もう声を出すのもつらい……でも、置いていかないで……っ'),
        ('あんたに裏切られたって分かってるのに、今もあんたを探してる……やだ、あたし……', 'あんたがあたしを差し出したのに、まだ名前を呼んでる……やだ、あたし……'),
        ('あんたの声だけ、聞かせて……あたしが誰か分からなくなる前に……', 'もう体が動かない……あたしを見てるなら、せめて名前を呼んでよ……！'),
        ('転校生……あたしを、忘れないで……', '転校生、お願い……連れて逃げて！　まだ終わりたくない、話したいことがあるの！'),
        ('お願い、あたしを一人にしないで……っ。あんたがあたしを捨てたのに……！', 'あんたのせいでこんな目に遭ってるのに……名前を呼んでしまうの、悔しい……'),
        ('もういや……何も考えられない……あたし、帰りたい……', 'やだ……みんなの声が頭に刺さる。転校生、あたしを一人にしないでよ！'),
        ('気持ちいいのに、怖い……っ。あたし、もうどっちなの……！', '痛いのに熱い……っ、もう何が気持ちいいのか分からない！'),
        ('もうだめ……声が出ない……あたしのこと、見ないで……', '声が出ない……でも、身体が勝手に震えて止まらない……誰か止めて！'),
        ('あっ、いや……あたし、まだ……もっとって、言いたくない……', 'やだ、もっとなんて言いたくない……あたしの声を聞かないで、お願い……'),
        ('何も見えない……あたし、まだここにいるの……？', '触らないで……っ、もうどこも痛いのよ！　あたしを人みたいに扱ってよ……！'),
        ('やだ……っ、どこにも行かないで……あたしはまだ……', 'あんた、聞こえてるなら止めてよ！　もう立てない、これ以上は無理……！'),
        ('助けて……あたしの声、聞こえてる？　お願い……', '息が……っ、怖い、痛い、帰りたい……っ。もういやよ……！'),
    ],
    6: [
        ('……あ、ん……', '……う……っ'),
        ('転校生……？　あ……', '……や、……'),
        ('や、だ……', 'いた……い……'),
        ('……うぅ……', '……ぁ、あ……'),
        ('や……め……', 'や……だ……'),
        ('……ぁ……', '……い、た……'),
    ],
    8: [
        ('やっと外に出られたわ……あんた、二度とあんな賭け方しないでよ', 'やっと外の空気が吸えた……あんた、あんな賭け方は二度としないでよ'),
        ('あたしは大丈夫。あんたの顔、そんなに青くしてどうするのよ', 'あたしの手、こんなに震えてる……あんたこそ顔色悪いわよ、大丈夫なの？'),
        ('帰ったらちゃんと話しなさい。無事だったからって、何もなかったことにはしないわ', '帰ったら全部話して。あんたを失うかと思った時、あたし、怖かったんだから！'),
        ('外に出られた……？　あんた、もうこんな所には連れてこないでよ', '外の空気がやっと吸えた……転校生、あんなところもう連れてこないでよ！'),
        ('転校生、まだ震えてるの？　……あたしだって平気じゃないわ', 'まだ耳が変……あの声が頭から離れないわ。あんたも平気なふりしないで'),
        ('ほら、歩けるわ。……あんたも手、震えてるじゃない', 'ちゃんと歩けるってば……っ、そんな顔しないで。あんたまで震えてるじゃない！'),
        ('何なのよ、あんな大金を賭けて……。あんた、正気じゃないわ！', '何なのよ、あんな大金を賭けて……あんた、自分が何を賭けてたか分かってたの？'),
        ('外に出ても気分が悪いわ。二度とこんな場所へは来たくない！', '外に出ても気分が悪い……あの空気が、まだ体にまとわりついてるみたい'),
        ('あたしは無事よ。だからって、あんたがしたことを許したわけじゃないわ', 'あたしは無事よ。でも、次に同じことをしたら、絶対に止めるからね！'),
    ],
}

CASE5_BLOCK = '''CASE 5
;--- 生贄ステージ 第5段階以降（初回儀式／崩壊後のリピート） ---
; ▼ 初回Level 5はまだ壊れていない最後の抵抗。壊れた後のPhase 5+は呻き・断片だけ。
IF IS_UNDERGROUND_PARTNER_BROKEN(35)
	; 既に壊れた後のリピート：関係性や状況を理解した会話にしない。
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……ぅ、あ……」
	ELSEIF A == 1
		PRINTFORMW 「や……め……て……」
	ELSE
		PRINTFORMW 「……い、た……」
	ENDIF
ELSEIF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あんたを好きだったのに……どうして、こんな目に遭わせるの……？　やだ……っ」
	ELSEIF A == 1
		PRINTFORMW 「あたし、まだ終わりたくない……っ。あんたの声を聞かせて、ここにいるって言ってよ！」
	ELSE
		PRINTFORMW 「目をそらさないで……あたしがあたしじゃなくなる前に、名前を呼んで……！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生、助けて……っ。あたし、まだ帰りたいの！　ここで終わりたくない！」
	ELSEIF A == 1
		PRINTFORMW 「捨てたのはあんたなのに、まだ名前を呼んでる……やだ、こんな自分……！」
	ELSE
		PRINTFORMW 「あたしを忘れないで……いや、忘れて！　こんな姿、覚えてほしくない……！」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3	; 【CAN_LUST】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あたしの体があたしの言うことを聞かない……っ、もう気持ちも痛みも分からない！」
	ELSEIF A == 1
		PRINTFORMW 「熱い、痛い、怖い……もう何が本当なのか分からないの……！」
	ELSE
		PRINTFORMW 「やだ……声が勝手に出る……でも、こんなの望んでない……っ！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「違う、あたしはまだあたしよ……っ。こんなふうに終わるのは嫌！」
	ELSEIF A == 1
		PRINTFORMW 「もう立てない……あんた、あたしがここにいるって覚えてて……！」
	ELSE
		PRINTFORMW 「やめて……っ、誰か止めて！　あたし、まだ消えたくない……！」
	ENDIF
ENDIF

'''

CASE7_BLOCK = '''CASE 7
;--- 精算・帰還（ARG=7: 今回の訪問で生贄にされた場合） ---
; ▼ 状況: 身代わり執行後の精算・帰還。壊れきっている場合は呻き・断片だけにする。
IF IS_UNDERGROUND_PARTNER_BROKEN(35)
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……ぅ、ぅ……」
	ELSEIF A == 1
		PRINTFORMW 「や……だ……」
	ELSE
		PRINTFORMW 「……あ、ん……」
	ENDIF
ELSEIF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「もう終わったの……？　耳がまだうるさい……あんた、ちゃんとここにいるの……？」
	ELSEIF A == 1
		PRINTFORMW 「あたしを一人にしないで……っ。今はあんたの声しか分からないの……」
	ELSE
		PRINTFORMW 「歩けない……っ、帰ったら眠らせて。今だけ、手を離さないで……」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生……ここにいたのね……あたし、まだ震えてる……」
	ELSEIF A == 1
		PRINTFORMW 「終わったって言われても、まだ怖いの……少しだけ、そばにいてよ」
	ELSE
		PRINTFORMW 「もう帰れるのね……急に触らないで。あんたでも、今は息が詰まるの……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「連れて帰るの？　……あんたを許してない。でも、今は一人じゃ立てないの」
	ELSEIF A == 1
		PRINTFORMW 「触らないで……っ。いや、置いていかないで……あたし、どうしたらいいの……」
	ELSE
		PRINTFORMW 「足も声も震えて止まらない……どうしてこんな目に遭わせたのよ……！」
	ENDIF
ENDIF

'''


def get_case_span(lines, start, case_no):
    label_index = next(i for i, line in enumerate(lines) if line.startswith(LABEL))
    end_label = next((i for i in range(label_index + 1, len(lines)) if lines[i].startswith('@')), len(lines))
    starts = [i for i in range(label_index, end_label) if re.match(rf'^CASE\s+{case_no}\s*$', lines[i].strip())]
    if len(starts) != 1:
        raise SystemExit(f'CASE {case_no} が一意に見つかりません')
    case_start = starts[0]
    case_end = next((i for i in range(case_start + 1, end_label) if re.match(r'^CASE(?:\s|ELSE)', lines[i].strip())), end_label)
    return case_start, case_end


def main():
    for pairs in LINE_REPLACEMENTS.values():
        for _, new in pairs:
            new.encode('cp932')
    for line in (CASE5_BLOCK + CASE7_BLOCK).splitlines():
        line.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')

    # First validate all exact line targets so a typo cannot cause a partial write.
    for case_no, pairs in LINE_REPLACEMENTS.items():
        start, end = get_case_span(lines, None, case_no)
        for old, new in pairs:
            old_matches = [i for i in range(start, end) if old in lines[i]]
            new_matches = [i for i in range(start, end) if new in lines[i]]
            if len(old_matches) != 1 and not (not old_matches and len(new_matches) == 1):
                raise SystemExit(f'CASE {case_no} 対象の台詞が一意に見つかりません: {old}')

    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        BACKUP.mkdir(parents=True, exist_ok=True)
        shutil.copy2(TARGET, backup_path)

    for case_no, pairs in LINE_REPLACEMENTS.items():
        start, end = get_case_span(lines, None, case_no)
        for old, new in pairs:
            matches = [i for i in range(start, end) if old in lines[i]]
            if matches:
                lines[matches[0]] = lines[matches[0]].replace(old, new, 1)

    # Replace the two multi-mode blocks with explicit broken-state fragments.
    start5, end5 = get_case_span(lines, None, 5)
    start6, _ = get_case_span(lines, None, 6)
    lines[start5:start6] = CASE5_BLOCK.rstrip('\n').split('\n')
    start7, end7 = get_case_span(lines, None, 7)
    lines[start7:end7] = CASE7_BLOCK.rstrip('\n').split('\n')

    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()

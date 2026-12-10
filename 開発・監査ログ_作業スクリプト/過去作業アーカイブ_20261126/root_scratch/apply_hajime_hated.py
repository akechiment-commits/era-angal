# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

def fill_blanks_in_func(func_name, end_func_name, dialog_list):
    start = -1
    end = -1
    for i, l in enumerate(lines):
        if l.startswith(func_name):
            start = i
        elif start != -1 and end_func_name and l.startswith(end_func_name):
            end = i
            break
    if end == -1:
        end = len(lines)
    
    blank_indices = []
    for i in range(start, end):
        if 'PRINTFORMW 「」' in lines[i] or 'PRINTFORML 「」' in lines[i]:
            blank_indices.append(i)
    
    print(f'{func_name}: found {len(blank_indices)} blanks, provided {len(dialog_list)} dialogs')
    assert len(blank_indices) == len(dialog_list), f'{func_name}: blank count mismatch ({len(blank_indices)} vs {len(dialog_list)})'
    
    for idx, d in zip(blank_indices, dialog_list):
        indent = lines[idx][:len(lines[idx]) - len(lines[idx].lstrip())]
        lines[idx] = indent + f'PRINTFORMW 「{d}」\n'

hated_com_dialogs = [
    # CASE 0: 愛撫
    # 快感 3
    "んっ……！ 身体が勝手に反応してるだけだよ……。あなたに触られて気持ちいいわけないでしょ……っ",
    "触らないで……っ！ こんなの、ただの神経の反射だよ……っ",
    "くっ……息がかかるだけでも不快なのに……っ。早く手を離して……",
    # 不快 3
    "触らないで。あなたの手が触れるだけで、鳥肌が立つよ",
    "気持ち悪いな……。お願いだから、気安く身体に触れないでほしいよ",
    "穢らわしいよ……。早くその手をどけて",

    # CASE 301: 会話 3
    "わたしは神さまなんかじゃないし、あなたと世間話をする気もないよ",
    "……何か言いたいの？ 聞く耳なんて持っていないよ",
    "無駄話に付き合う時間はないよ。早く用件だけ済ませて",

    # CASE 303: スキンシップ 3
    "馴れ馴れしく近寄らないで。……一歩下がってくれる？",
    "わたしの髪に触らないで。あなたに触れられる筋合いはないよ",
    "気安く肩に手を置かないでほしいな。すごく不快だよ",

    # CASE 311: 甘い言葉 3
    "そんな口先だけの言葉、聞いてるだけで反吐が出るよ",
    "軽々しく愛を語らないで。あなたの言葉には、一片の誠意も感じられないよ",
    "……滑稽だね。そんな言葉でわたしが喜ぶとでも思ったの？",

    # CASE 1: クンニ
    # 快感 3
    "あっ……！ やめて、そんなところ舐めないで……っ！ 身体が熱くなるのが悔しいよ……っ",
    "んんっ……！ 嫌……っ、声なんて出さないんだから……っ！",
    "ひどいよ……こんな辱め……。頭が痺れてくるのが耐えられない……っ",
    # 不快 3
    "やめて！ ぞっとするよ……そんな不浄な口を押し付けないで！",
    "気持ち悪い……！ 早くそこから顔を離して！",
    "信じられない……。よくそんな下劣なことができるね",

    # CASE 5: 胸愛撫
    # 快感 3
    "んあ……っ！ 胸を抓らないで……っ。快感なんて、感じてないよ……っ",
    "くっ……！ 身体の奥が疼くのが、惨めでたまらないよ……っ",
    "ああっ……！ 触らないで……っ、息が乱れるのを見ないで……！",
    # 不快 3
    "乱暴に掴まないで。痛いし、ただただ不快だよ",
    "巫女の身体を弄んで満足？ 本当に軽蔑するよ",
    "服の上からでも胸糞が悪いよ。早く手を離して",

    # CASE 8: 指挿入れ
    # 快感 3
    "いやっ……！ 奥を弄らないで……っ！ 中が熱くなるなんて、嘘だよ……っ！",
    "あぐっ……！ 抜いて、早く抜いて……っ！ おかしくなっちゃう……っ！",
    "んんっ……！ 身体が裏切っていく……こんなの耐えられないよ……っ",
    # 不快 3
    "やめて……っ！ 乱暴に指を突っ込まないで……痛いよ……っ！",
    "汚らわしい……！ わたしの中を土足で踏み荒らさないで！",
    "神樹の怒りに触れるよ……。こんな真似、絶対に許されないから……っ",

    # CASE 4: フェラする
    # 快感 3
    "あっ……！ そ、そんな舌遣いで……っ！ 男の身体にされただけで、こんな……っ",
    "んんっ……！ やめなさい……っ！ 吐息がかかるたび、腰が跳ねちゃう……っ",
    "あはっ……！ 屈辱なのに……っ、快感に抗えないなんて……っ！",
    # 不快 3
    "やめて……気持ち悪いよ。そんなところ、口に含まないで……！",
    "ぞっとするよ……。早く口を離して、視界に入らないで",
    "こんなの、何の罰なの……。ただただ屈辱だよ……",

    # CASE 191: 手淫する
    # 快感 3
    "くっ……！ 握らないで……っ！ 指の動きを止めてよ……っ！",
    "ああっ……！ そこを擦られたら……っ、我慢なんて……っ！",
    "んっ……！ あなたの手で熱くさせられるなんて……最悪だよ……っ",
    # 不快 3
    "触らないで……！ 乱暴にしごかないで、痛いよ……！",
    "不気味な感触だよ……。早くその手を離してほしいな",
    "こんな穢らわしいものに触って……あなた、正気じゃないよ",

    # CASEELSE: その他のコマンド全般 3
    "こんなことして何になるの？ あなたの考えることは理解できないよ",
    "……勝手にすればいいよ。わたしの心までは、絶対に屈しないから",
    "早く終わらせて。同じ空気を吸っているだけでも苦痛なんだから"
]

fill_blanks_in_func('@KOJO_HATED_COM_K69', '@KOJO_HATED_PARTNER_K69', hated_com_dialogs)

hated_partner_dialogs = [
    "わたしを呼んだの？ ……用がないなら、すぐに帰らせてほしいな",
    "何をしに来たの？ あなたの相手をする気なんて、これっぽっちもないよ",
    "……ため息しか出ないよ。神社の仕事があるから、早く済ませて"
]
fill_blanks_in_func('@KOJO_HATED_PARTNER_K69', '@KOJO_HATED_START_K69', hated_partner_dialogs)

hated_start_dialogs = [
    "また始める気？ ……どうぞ勝手に。わたしは心を無にするだけだから",
    "本当に懲りない人だね。わたしがあなたに心を開くことなんて、絶対にないよ",
    "……時間を無駄にするのが好きなんだね。早く終わらせて"
]
fill_blanks_in_func('@KOJO_HATED_START_K69', '@KOJO_HATED_END_K69', hated_start_dialogs)

hated_end_dialogs = [
    "やっと終わり？ それじゃあ、もう近寄らないで。二度と顔も見たくないよ",
    "終わったならさっさと出ていって。神聖な空気が汚れてしまうから",
    "……清めの塩を撒いておかないとね。さようなら"
]
fill_blanks_in_func('@KOJO_HATED_END_K69', '@KOJO_ASSI_COM_K69', hated_end_dialogs)

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(lines)

print('Applied hated dialogs successfully!')

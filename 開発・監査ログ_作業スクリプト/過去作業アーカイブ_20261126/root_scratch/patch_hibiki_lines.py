# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932', errors='replace') as f:
    lines = f.readlines()

new_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    
    # 1. DATE_DATE_K71
    if line.startswith('@DATE_DATE_K71'):
        new_lines.append('@DATE_DATE_K71\n')
        new_lines.append('IF TALENT:85\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「転校生くんとデートやなんて、めっちゃワクワクするわ！ 水族館行こ、水族館！ お魚ぎょうさん見たいねん♪」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「ふふっ、今日は水着やなくて私服やで？ どない？ うち、似合ってるかな……転校生くんに可愛いって思われたいねん」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「手ぇ繋いで歩こ！ うち、足早やから置いていかんように、しっかり握っててな、転校生くん♪」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ELSE\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「お出かけ付き合うたるわ！ でも運動不足やからって、急に長距離走らされたらかなわんで〜」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「たまにはプールの外でのんびり過ごすのもええな。転校生くん、案内頼むで！」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「喉乾いたなぁ。あそこの売店でジュース買うてこか？ うち、パパッと走って買ってくるわ！」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ENDIF\n')
        new_lines.append('RETURN 1\n')
        # skip old @DATE_DATE_K71 and RETURN 0
        i += 1
        while i < len(lines) and lines[i].strip() in ['RETURN 0', '']:
            if lines[i].strip() == 'RETURN 0':
                i += 1
                break
            i += 1
        continue

    # 2. COSTUME_SHOW_K71
    if line.startswith('@COSTUME_SHOW_K71'):
        new_lines.append('@COSTUME_SHOW_K71\n')
        new_lines.append('IF TALENT:85\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「じゃーん！ 着替えてみたんやけど……ど、どないかな？ 普段ジャージばっかりやから、めっちゃ照れるわ……」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「転校生くん、あんまりジロジロ見んといてぇな……。でも、気に入ってくれたんなら、うち、嬉しいわ♪」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「ふふっ、転校生くんの好みに合わせて選んでみたんやで。今日のうちは、水泳部の棗ひびきやなくて、転校生くんの彼女やからな♪」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ELSE\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「こんな感じに着替えてみたで！ 動きやすくてええ感じやな。うち、似合ってる？」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「普段着慣れへん服着ると、なんか背筋が伸びるわ。転校生くん、変やない？」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「どうや？ 派手すぎへん？ 転校生くんがええって言うてくれるなら安心やけどな」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ENDIF\n')
        new_lines.append('RETURN 1\n')
        # Skip until @COSTUME_PLAY_SHOW_K71
        while i < len(lines) and not lines[i].startswith('@COSTUME_PLAY_SHOW_K71'):
            i += 1
        continue

    # 3. COSTUME_PLAY_SHOW_K71
    if line.startswith('@COSTUME_PLAY_SHOW_K71'):
        new_lines.append('@COSTUME_PLAY_SHOW_K71\n')
        new_lines.append('IF TALENT:85\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「うわぁ……こんな格好させられるなんて、競泳水着より恥ずかしいわ……っ！ 転校生くん、変やない……？」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「んもうっ、転校生くんのスケベ！ でも……転校生くんが喜んでくれる顔見たら、着てよかったって思てまうわ……♪」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「ふふっ、似合ってる？ 転校生くん専属の水泳メイドやで〜♪ ご主人様、泳ぎの特訓しましょか？ なんてな！」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ELSE\n')
        new_lines.append('\tA = RAND:3\n')
        new_lines.append('\tIF A == 0\n')
        new_lines.append('\t\tPRINTFORMW 「うげぇ……なんやこの際どい衣装!? 誰かに見られたら穴掘って埋まりたいわ……！」\n')
        new_lines.append('\tELSEIF A == 1\n')
        new_lines.append('\t\tPRINTFORMW 「転校生くんって、こういう趣味あったんやな……。意外とおませさんやんか」\n')
        new_lines.append('\tELSE\n')
        new_lines.append('\t\tPRINTFORMW 「スースーして落ち着かへんわ！ 早く着替えてええ？ 風邪引いてまうわ！」\n')
        new_lines.append('\tENDIF\n')
        new_lines.append('ENDIF\n')
        new_lines.append('RETURN 1\n')
        # Skip until next section
        while i < len(lines) and not lines[i].startswith(';---') and not lines[i].startswith('@'):
            i += 1
        continue

    # 4. Enhance KOJO_ASSI_COM_K71 CASE 191
    if 'CASE 191' in line and '手コキ' in line:
        new_lines.append(line)
        new_lines.append('\t\tIF ABL:9 <= 2\n')
        new_lines.append('\t\t\tPRINTFORMW 「ひゃぅ……っ!? 手で……優しく撫でられるの、くすぐったいような……変な感じやわ……っ」\n')
        new_lines.append('\t\t\tPRINTFORMW 「ん、あ……っ。女の子の手ぇって、めっちゃ柔らかいんやな……ドキドキするわ……」\n')
        new_lines.append('\t\tELSE\n')
        new_lines.append('\t\t\tPRINTFORMW 「んあぁっ……♪ %LOCALS%の手つき、めっちゃ気持ちええわ……っ、腰が浮いちゃう……っ♪」\n')
        new_lines.append('\t\t\tPRINTFORMW 「ふふっ、優しく擦ってくれてありがとうな……♪ うちも、お返ししたくなってきたわ……♪」\n')
        new_lines.append('\t\tENDIF\n')
        i += 1
        # skip old PRINTFORMW
        if i < len(lines) and 'PRINTFORMW' in lines[i]:
            i += 1
        continue

    # 5. Fix double SIF CFLAG:2 <= -100 in KOJO_FAINT_K71
    if line.startswith('@KOJO_FAINT_K71'):
        new_lines.append(line)
        new_lines.append('; 嫌悪時は口上を出さない二重ガード\n')
        new_lines.append('SIF CFLAG:2 <= -100\n')
        new_lines.append('\tRETURN 0\n')
        # skip next few lines if they are duplicate guards
        i += 1
        while i < len(lines) and ('CFLAG:2 <= -100' in lines[i] or 'RETURN 0' in lines[i] or lines[i].strip().startswith(';')):
            if lines[i].startswith('SELECTCASE'):
                break
            i += 1
        continue

    new_lines.append(line)
    i += 1

out_text = ''.join(new_lines)
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'wb') as f:
    f.write(out_text.encode('cp932'))

print("CHAR_71 successfully updated by line parser.")

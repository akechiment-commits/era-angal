# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'rb') as f:
    raw = f.read()

text = raw.decode('cp932', errors='replace')
lines = text.splitlines(keepends=True)

# Find function start indices
func_indices = {}
for idx, l in enumerate(lines):
    if l.startswith('@'):
        name = l.strip().split(';')[0].strip()
        func_indices[name] = idx

print("Found functions:", [k for k in func_indices.keys() if 'DATE' in k or 'COSTUME' in k or 'FAINT' in k or 'ASSI' in k])

# 1. Replace DATE_DATE_K71
if '@DATE_DATE_K71' in func_indices:
    d_idx = func_indices['@DATE_DATE_K71']
    # find next @
    next_idx = d_idx + 1
    while next_idx < len(lines) and not lines[next_idx].startswith('@'):
        next_idx += 1
    
    date_replacement = [
        '@DATE_DATE_K71\n',
        'IF TALENT:85\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「転校生くんとデートやなんて、めっちゃワクワクするわ！ 水族館行こ、水族館！ お魚ぎょうさん見たいねん♪」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「ふふっ、今日は水着やなくて私服やで？ どない？ うち、似合ってるかな……転校生くんに可愛いって思われたいねん」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「手ぇ繋いで歩こ！ うち、足早やから置いていかんように、しっかり握っててな、転校生くん♪」\n',
        '\tENDIF\n',
        'ELSE\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「お出かけ付き合うたるわ！ でも運動不足やからって、急に長距離走らされたらかなわんで〜」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「たまにはプールの外でのんびり過ごすのもええな。転校生くん、案内頼むで！」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「喉乾いたなぁ。あそこの売店でジュース買うてこか？ うち、パパッと走って買ってくるわ！」\n',
        '\tENDIF\n',
        'ENDIF\n',
        'RETURN 1\n\n\n'
    ]
    lines[d_idx:next_idx] = date_replacement

# Recompute indices
func_indices = {}
for idx, l in enumerate(lines):
    if l.startswith('@'):
        name = l.strip().split(';')[0].strip()
        func_indices[name] = idx

# 2. Replace COSTUME_SHOW_K71
if '@COSTUME_SHOW_K71' in func_indices:
    c_idx = func_indices['@COSTUME_SHOW_K71']
    next_idx = c_idx + 1
    while next_idx < len(lines) and not lines[next_idx].startswith('@'):
        next_idx += 1
    
    costume_replacement = [
        '@COSTUME_SHOW_K71\n',
        '; 註: 着衣変更時の着衣台詞と照合。着衣の種類は地の文にある前提で、本人の気概。\n',
        'IF TALENT:85\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「じゃーん！ 着替えてみたんやけど……ど、どないかな？ 普段ジャージばっかりやから、めっちゃ照れるわ……」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「転校生くん、あんまりジロジロ見んといてぇな……。でも、気に入ってくれたんなら、うち、嬉しいわ♪」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「ふふっ、転校生くんの好みに合わせて選んでみたんやで。今日のうちは、水泳部の棗ひびきやなくて、転校生くんの彼女やからな♪」\n',
        '\tENDIF\n',
        'ELSE\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「こんな感じに着替えてみたで！ 動きやすくてええ感じやな。うち、似合ってる？」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「普段着慣れへん服着ると、なんか背筋が伸びるわ。転校生くん、変やない？」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「どうや？ 派手すぎへん？ 転校生くんがええって言うてくれるなら安心やけどな」\n',
        '\tENDIF\n',
        'ENDIF\n',
        'RETURN 1\n\n\n'
    ]
    lines[c_idx:next_idx] = costume_replacement

# Recompute indices
func_indices = {}
for idx, l in enumerate(lines):
    if l.startswith('@'):
        name = l.strip().split(';')[0].strip()
        func_indices[name] = idx

# 3. Replace COSTUME_PLAY_SHOW_K71
if '@COSTUME_PLAY_SHOW_K71' in func_indices:
    cp_idx = func_indices['@COSTUME_PLAY_SHOW_K71']
    next_idx = cp_idx + 1
    while next_idx < len(lines) and not lines[next_idx].startswith('@'):
        next_idx += 1
    
    costume_play_replacement = [
        '@COSTUME_PLAY_SHOW_K71\n',
        '; 註: ウフフのコスプレ時。着衣を着たままの色気と照合。\n',
        'IF TALENT:85\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「うわぁ……こんな格好させられるなんて、競泳水着より恥ずかしいわ……っ！ 転校生くん、変やない……？」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「んもうっ、転校生くんのスケベ！ でも……転校生くんが喜んでくれる顔見たら、着てよかったって思てまうわ……♪」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「ふふっ、似合ってる？ 転校生くん専属の水泳メイドやで〜♪ ご主人様、泳ぎの特訓しましょか？ なんてな！」\n',
        '\tENDIF\n',
        'ELSE\n',
        '\tA = RAND:3\n',
        '\tIF A == 0\n',
        '\t\tPRINTFORMW 「うげぇ……なんやこの際どい衣装!? 誰かに見られたら穴掘って埋まりたいわ……！」\n',
        '\tELSEIF A == 1\n',
        '\t\tPRINTFORMW 「転校生くんって、こういう趣味あったんやな……。意外とおませさんやんか」\n',
        '\tELSE\n',
        '\t\tPRINTFORMW 「スースーして落ち着かへんわ！ 早く着替えてええ？ 風邪引いてまうわ！」\n',
        '\tENDIF\n',
        'ENDIF\n',
        'RETURN 1\n\n\n'
    ]
    lines[cp_idx:next_idx] = costume_play_replacement

# 4. Enhance CASE 191 in KOJO_ASSI_COM_K71
for idx, l in enumerate(lines):
    if 'CASE 191' in l and idx + 1 < len(lines):
        if 'PRINTFORMW' in lines[idx+1]:
            lines[idx+1:idx+2] = [
                '\t\tIF ABL:9 <= 2\n',
                '\t\t\tPRINTFORMW 「ひゃぅ……っ!? 手で……優しく撫でられるの、くすぐったいような……変な感じやわ……っ」\n',
                '\t\t\tPRINTFORMW 「ん、あ……っ。女の子の手ぇって、めっちゃ柔らかいんやな……ドキドキするわ……」\n',
                '\t\tELSE\n',
                '\t\t\tPRINTFORMW 「んあぁっ……♪ %LOCALS%の手つき、めっちゃ気持ちええわ……っ、腰が浮いちゃう……っ♪」\n',
                '\t\t\tPRINTFORMW 「ふふっ、優しく擦ってくれてありがとうな……♪ うちも、お返ししたくなってきたわ……♪」\n',
                '\t\tENDIF\n'
            ]
            break

# 5. Fix KOJO_FAINT_K71 header
if '@KOJO_FAINT_K71, ARG' in func_indices:
    f_idx = func_indices['@KOJO_FAINT_K71, ARG']
    # Check lines around f_idx
    chunk = lines[f_idx:f_idx+8]
    # Replace with clean single guard
    lines[f_idx:f_idx+8] = [
        '@KOJO_FAINT_K71, ARG\n',
        '; 嫌悪時は口上を出さない二重ガード\n',
        'SIF CFLAG:2 <= -100\n',
        '\tRETURN 0\n',
        'SELECTCASE ARG\n'
    ]

# Write back
out_content = ''.join(lines)
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'wb') as f:
    f.write(out_content.encode('cp932'))

print("CHAR_71 successfully updated by index slicing!")

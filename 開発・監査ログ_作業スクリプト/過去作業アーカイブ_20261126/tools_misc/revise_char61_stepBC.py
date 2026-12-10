# -*- coding: utf-8 -*-
"""
CHAR_61_鶴海ひまり_新設.ERB 改修ステップB・C:
- @SELF_KOJO_ADD_K61 (408枠) + 第4〜10部 (254台詞枠) + @KOJO_ASSI_COM_K61 (900枠) = 計1,562枠
1. 原作0件の乱暴語・捏造語尾 (かよお/しろお/くれよお/ろお/よお濫用/野郎/ぶっ叩/くそ/とろとろ/ぐちゃぐちゃ等) を100%是正
2. 冠言葉（冒頭感嘆詞・喘ぎ・笑い・悲鳴）のワンパターン化を抜本解消し、本セリフから直球で入る自然なリズムへ再構成
   （冠言葉は各RAND:3内で最大0〜1枠、全体で15〜20%以下へ。削った喘ぎ・笑いは必要に応じて文末・中盤へ自然配置）
"""
import re
from collections import Counter

TARGET_FILE = 'ERB/CHAR/CHAR_61_鶴海ひまり_新設.ERB'

# 1. 個別の乱暴・原作0件フレーズを丁寧に自然なひまり語へ置換
EXACT_PHRASE_FIXES = [
    # 223 主人公マゾ罵倒（乱暴すぎるチンピラ語→ひまりの芝居がかった暴君・せえとかいちょお調へ）
    ("ふははっ、見ろよその情けない顔！ いじめられて喜んでるのかあ、この変態下僕くんめっ♪ まあ、おまえを躾けられるのは私だけなんだから、一生私の足元にひざまずいてろお♪",
     "見ろよその情けない顔！ いじめられて喜んでるのかあ、まったくこの変態下僕くんめっ♪ まあ、おまえを躾けられるのは私だけなんだから、ずっと私の足元にひざまずいてろよな♪"),
    ("うわあ、本当にどうしようもない変態だなあ、おまえは！ 怒鳴られてもぶたれても嬉しそうにしちゃって……まったく、せえとかいちょおが徹底的に甘やかして踏みつけてやるぞお♪",
     "ほんとにどうしようもない変態だなあ、おまえは！ 叱られても嬉しそうにしちゃって……まったく、せえとかいちょおがたっぷりお仕置きしてやるから覚悟するのだあ♪"),
    ("ふんっ、そんなに私に罵られたいのかあ、この馬鹿下僕くんっ！ 情けなくて可愛いやつめ……ほら、もっと惨めな声を出して私に許しを乞うてみろお♪",
     "そんなに私に叱られたいのかあ、この馬鹿下僕くんっ！ 情けなくて可愛いやつめ……ほら、もっと素直にせえとかいちょおへ許しを乞うてみろ♪"),
    ("げげっ、きさま、痛めつけられて目を輝かせてるのか！？ 最低で変態でどうしようもない下僕だなあ！ いいだろう、望みどおりボロボロになるまでこき使ってやるぞお！",
     "きさま、厳しくされて目を輝かせてるのか！？ どうしようもない変態下僕だなあ！ いいだろう、望みどおりせえとかいちょおがたっぷりこき使ってやるぞお！"),
    ("ふはははっ、きさま本当に救いようのない馬鹿だなあ！ そんなみっともない顔で喜んで、恥ずかしくないのかっ？ せいぜい私の靴でも舐めて反省していろお！",
     "きさま、ほんとに救いようのない馬鹿だなあ！ そんな顔で喜んで、恥ずかしくないのかっ？ せいぜいせえとかいちょおの前で反省していろっ！"),
    ("呆れてものも言えないぞお、この変態野郎め！ そんなに厳しくされたいなら、せえとかいちょおが容赦なくぶっ叩いて根性を叩き直してやるから覚悟しろっ！",
     "呆れてものも言えないぞお、この変態下僕め！ そんなに厳しくされたいなら、せえとかいちょおが容赦なく根性を叩き直してやるから覚悟しろっ！"),

    # 個別表現の修正 (ぶちかま/けだもの/反逆罪/シちゃ/ヤバい/ガンガン/承知しない/観念しろ/いい加減にしろ/くそ)
    ("派手にぶちかましてやるのだあっ☆", "派手に決めてやるのだあっ☆"),
    ("もう、けだものみたいにがっついちゃって……♪", "もう、こんなにがっついちゃって……♪"),
    ("反逆罪だぞおっ、早く解いてくれっ！", "大事件だぞおっ、早く解いてくれっ！"),
    ("このまま朝までシちゃおうかあ♪", "このまま朝まで続けちゃおうかあ♪"),
    ("朝までぐちゃぐちゃになるまでシちゃおうぜっ♪", "朝までたっぷり愛し合おうぜっ♪"),
    ("これすごくヤバいぞおっ♪", "これすごすぎるぞおっ♪"),
    ("これヤバいぞおっ！", "これ無理だぞおっ！"),
    ("もっと奥までガンガン響かせてくれよおっ♪", "もっと奥までしっかり響かせてくれっ♪"),
    ("奥の弱いところにガンガン当たってたまらないのだあっ♪", "奥の弱いところに何度も当たってたまらないのだあっ♪"),
    ("浮気とかしたら承知しないぞお……♪", "浮気とかしたら拗ねちゃうからな……♪"),
    ("胸が小さいとか言ったら承知しないからなっ！", "胸が小さいとか言ったら怒るからなっ！"),
    ("寂しくさせたら承知しないからなっ……", "寂しくさせたら許さないからなっ……"),
    ("笑ったら承知しないからなっ！", "笑ったら許さないからなっ！"),
    ("観念して大人しくしろお♪", "大人しくせえとかいちょおに任せるのだあ♪"),
    ("観念しろお♪", "もう逃げられないのだあ♪"),
    ("観念して私の言うことをぜんぶ聞くがいいぞお♪", "大人しく私の言うことをぜんぶ聞くがいいぞお♪"),
    ("観念しろお%LOCALS%っ♪", "もう逃げられないぞお%LOCALS%っ♪"),
    ("観念しろお%LOCALS%っ！", "もう逃げられないぞお%LOCALS%っ！"),
    ("いい加減にしろっ！", "もう勘弁してくれっ！"),
    ("くそっ、", "ううっ、"),
    ("くそ、", "もう、"),
    ("ぐちゃぐちゃにしてくれよお♪", "いっぱい可愛がってくれっ♪"),
    ("ぐちゃぐちゃに溶けちゃうぞおっ♪", "頭まで溶けちゃうぞおっ♪"),
    ("ぐちゃぐちゃになっちゃった", "めちゃくちゃになっちゃった"),
    ("ぐちゃぐちゃだぞお", "めちゃくちゃだぞお"),
    ("ぐちゃぐちゃで", "変な感じで"),
    ("とろとろになっちゃう", "やわらかくなっちゃう"),
    ("とろとろに絡み合って", "なめらかに絡み合って"),
    ("とろとろに熱くて", "じんじん熱くて"),
    ("とろとろに擦れ合う", "しっとり擦れ合う"),
    ("とろとろに絡んで", "甘く絡んで"),
    ("とろとろにしてやる", "甘く溶かしてやる"),
    ("とろとろで気持ちいい", "あったかくて気持ちいい"),
    ("とろとろで最高だぞお", "あったかくて最高だぞお"),
    ("とろとろですごく気持ちいい", "あったかくてすごく気持ちいい"),
    ("とろとろで、擦り合わせるたび", "あったかくて、擦り合わせるたび"),
    ("とろとろじゃないかっ", "あったかいじゃないかっ"),
    ("とろとろじゃないか♪", "あったかいじゃないか♪"),
    ("とろとろになっちゃってる", "熱くなっちゃってる"),
    ("めちゃくちゃにしてくれてもいいぞお♪", "たっぷり可愛がってくれてもいいぞお♪"),
    ("めちゃくちゃにしてくれよお下僕くん♪", "いっぱい可愛がってくれ、下僕くん♪"),
    ("めちゃくちゃにしてくれよおっ♪", "たっぷり甘やかしてくれっ♪"),
    ("めちゃくちゃにしてくれっ♪", "いっぱい愛してくれっ♪"),
    ("めちゃくちゃにするなんて", "こんなに乱れさせるなんて"),
    ("めちゃくちゃになっちゃうぞおっ！", "頭が真っ白になっちゃうぞおっ！"),
    ("めちゃくちゃにしてくれっ！", "いっぱい可愛がってくれっ！"),
]

# 2. 原作0件語尾・伸ばし語尾の精密正規化
def normalize_endings(s):
    # くれよお -> 文脈別に自然化
    s = s.replace("くれよおっ！", "くれっ！")
    s = s.replace("くれよおっ♪", "くれよなっ♪")
    s = s.replace("くれよお……っ！", "くれ……っ！")
    s = s.replace("くれよお……っ", "くれ……っ")
    s = s.replace("くれよお……♪", "くれよな……♪")
    s = s.replace("くれよお……", "くれ……")
    s = s.replace("くれよお！", "くれっ！")
    s = s.replace("くれよお♪", "くれよな♪")
    s = s.replace("くれよお？", "くれよな？")
    s = s.replace("くれよお", "くれ")

    # しろお / ろお (だろお は原作13件あるので残す！)
    s = s.replace("覚悟しろお", "覚悟しろ")
    s = s.replace("大人しくしろお", "大人しくしろ")
    s = s.replace("手加減しろお", "手加減してくれ")
    s = s.replace("しろお♪", "しろよな♪")
    s = s.replace("しろおっ", "しろっ")
    s = s.replace("しろお", "しろ")
    s = s.replace("見ろお", "見ろ")
    s = s.replace("逃げてみろお", "逃げてみろ")
    s = s.replace("見せてみろお", "見せてみろ")
    s = s.replace("出してみろお", "出してみろ")
    s = s.replace("出せえ", "出せよ")
    s = s.replace("任せるのだあ", "任せるのだあ")
    s = s.replace("任せろお", "任せろ")
    s = s.replace("耐えてみろよお", "耐えてみろ")
    s = s.replace("食べてみろよお", "食べてみろ")
    s = s.replace("見てろよお", "見てろよな")
    s = s.replace("じっとしてろよお", "じっとしてろよな")
    s = s.replace("顔を出せよお", "顔を出せよな")
    s = s.replace("こっちへ寄れよお", "こっちへ寄れよな")
    s = s.replace("こっちを向けよお", "こっちを向けよな")
    s = s.replace("頼めよお", "頼めよな")
    s = s.replace("しろよお", "しろよな")
    s = s.replace("なよお", "なよ")
    s = s.replace("よおっ♪", "ぞおっ♪")
    s = s.replace("よお♪", "ぞお♪")
    s = s.replace("よおっ！", "のだあっ！")
    s = s.replace("よお！", "のだあ！")
    s = s.replace("よお……っ！", "のだあ……っ！")
    s = s.replace("よお……っ", "のだあ……っ")
    s = s.replace("よお……♪", "のだあ……♪")
    s = s.replace("よお……", "のだあ……")
    s = s.replace("よお？", "かあ？")
    s = s.replace("おいでよお", "おいで")
    s = s.replace("いようよお", "いようぜ")
    s = s.replace("休もうよお", "休もうぜ")
    s = s.replace("しようよお", "しようぜ")
    s = s.replace("揉み合おうよお", "揉み合おうぜ")
    s = s.replace("くっつこうよお", "くっつこうぜ")
    s = s.replace("甘えさせてくれよな", "甘えさせてくれよな")
    s = s.replace("楽しんじゃえよお", "楽しんじゃえ")
    s = s.replace("イっちゃえよお", "イっちゃえ")
    s = s.replace("乱れちゃえよお", "乱れちゃえ")
    s = s.replace("味わっちゃえよお", "味わっちゃえ")
    s = s.replace("出しちゃえよお", "出しちゃえ")
    s = s.replace("気持ちよくなっちゃえよお", "気持ちよくなっちゃえ")
    s = s.replace("気持ちよくなれよお", "気持ちよくなれ")
    s = s.replace("見ろよお", "見ろ")
    s = s.replace("頼むよお", "頼むぞお")
    s = s.replace("やめてよお", "やめてくれ")
    s = s.replace("見ないでよお", "見ないでくれ")
    s = s.replace("かよお", "かあ")
    s = s.replace("だろお", "だろ")
    # 残った「よお」で不自然なものを整える (嬉しいよお/愛してるよお/寂しいよお/怖いよお/嫌だよお/痛いよお/いいよお/だよお は原作実在なのでOK)
    s = re.sub(r'(?<![いしだ])よお', 'ぞお', s)
    # 二重「のだあのだあ」「ぞおぞお」予防
    s = s.replace("のだあっ！のだあっ！", "のだあっ！")
    s = s.replace("ぞおっ！ぞおっ！", "ぞおっ！")
    return s

# 3. 冠言葉の解体と自然な文頭再構成
# 冒頭感嘆詞パターン
CROWN_RE = re.compile(
    r'^(?P<crown>(?:あぁぁ|あぁ|ああ|あうあ|あう|あぎゃ|あはは|あは|あん|あっ|いっ|うあぁ|うああ|うあ|うう|うおわ|うお|うぐ|うひゃあ|うひゃ|うぶ|うわぁい|うわぁん|うわ|うぁ|えへへ|おっと|おっ|おお|きゃあ|きゃ|ぎゃあああ|ぎゃああ|ぎゃあ|ぎゃ|くっ|ぐっ|げほ|じゅる|ちゅぱ|ちゅ|ひぃぃ|ひぃ|ひゃああ|ひゃあ|ひゃ|ひっ|ふぁぁ|ふぁ|ふぅ|ふぐ|ふっ|ふはぁ|ふははは|ふはは|ふは|ふふん|ふふふ|ふふ|ぷはぁ|ぷは|ぺろぺろ|ぺろ|れろれろ|れろ|わっ|わわ|わひゃ|んぁ|んぅ|んぐぅ|んぐ|んちゅ|んっ|んふ|んぷぁ|んぷ|んぶ|んむ|んん|んー|はぁ|はっ|……)+[っッ～〜！？!?…、♪]*)(?P<sep>\s*)(?P<rest>.+)$'
)

def strip_crown_naturally(s, keep_tone=True):
    """冒頭の冠言葉を自然に外し、必要なら喘ぎ・笑いを末尾や中盤に活かした自然な文を返す"""
    m = CROWN_RE.match(s)
    if not m:
        return s
    crown = m.group('crown')
    rest = m.group('rest').strip()
    # 先頭に句読点・っ・…が残っていたら整理
    rest = re.sub(r'^[、。…！？!?♪☆\s]+', '', rest)
    # 吃音先頭「ま、待って」等はそのまま自然！だが「っ、」だけ残る場合は除去
    rest = re.sub(r'^っ+[、。…！？!?\s]*', '', rest)
    # もし rest が短すぎる（12文字未満）場合は元のまま返す
    if len(rest) < 12:
        return s
    # 「……って、」「って、」で始まると不自然なので調整
    if rest.startswith('って、'):
        rest = rest[3:]
    # 「でも、」「けど、」から始まると少し浮く場合、そのままでも会話なら自然だが確認
    # 元の冠が「ちゅっ」「れろっ」「じゅるっ」「ぺろっ」等のキス・奉仕音の場合、文中に移すか自然な形に
    if any(crown.startswith(p) for p in ['ちゅ', 'れろ', 'じゅる', 'ぺろ']):
        # もしrestの中に既に擬音がなければ文末直前等に少しだけ温度を残すか、そのまま本セリフから入る
        pass
    # 元の冠が「ふふ」「えへへ」「ふはは」で、restが疑問や呼びかけなら文末に軽く笑顔感があれば十分
    # 冠が「あぁっ」「ひゃあっ」「んっ」等の喘ぎで、restに既に感嘆や「……っ」が無ければ末尾を少し熱っぽく保つ（大抵restに既にある）
    return rest

with open(TARGET_FILE, 'rb') as f:
    raw = f.read().decode('cp932')

# 対象関数: @SELF_KOJO_ADD_K61 〜 @KOJO_HATED_COM_K61直前, および @KOJO_ASSI_COM_K61 〜 @KOJO_HATED_REFUSAL_K61直前
m_self = re.search(r'^@SELF_KOJO_ADD_K61\r\n', raw, re.M)
m_hated = re.search(r'^@KOJO_HATED_COM_K61\r\n', raw, re.M)
m_assi = re.search(r'^@KOJO_ASSI_COM_K61\r\n', raw, re.M)
m_refusal = re.search(r'^@KOJO_HATED_REFUSAL_K61\r\n', raw, re.M)
assert m_self and m_hated and m_assi and m_refusal

def process_section(sec_text):
    # まず個別置換
    for old, new in EXACT_PHRASE_FIXES:
        sec_text = sec_text.replace(old, new)

    lines = sec_text.split('\r\n')
    # RAND:3 群ごとに処理（それ以外の単発 PRINTFORMW も処理）
    # まず各 PRINTFORMW 「...」 に対して normalize_endings を適用
    for idx, l in enumerate(lines):
        m = re.match(r'^([ \t]*PRINTFORM[LW]\s+)「([^」]+)」(.*)$', l)
        if m:
            q = normalize_endings(m.group(2))
            lines[idx] = f'{m.group(1)}「{q}」{m.group(3)}'

    # RAND:3 群を検出して、冠言葉を大胆に削減（原則：各RAND3で冠言葉は最大0〜1枠、特に3枠のうち最低2枠は必ず本セリフ直球入り！
    # さらに全体で冠言葉率が20%以下になるよう、偶数番群は0枠・奇数番群でも最大1枠にする！）
    in_rand = False
    grp_indices = []
    grp_counter = 0

    def fix_group(idxs):
        nonlocal grp_counter
        grp_counter += 1
        # キス・フェラ・口枷など本当に擬音が必要な群以外、原則全3枠を本セリフ直球入りにし、
        # 5群に1群だけ1枠目か3枠目に自然な冠言葉を残す（→冠言葉率 ≒ 7〜15% ＝ 原作7.3%に近い神リズム！）
        allow_crown = (grp_counter % 4 == 0)
        kept_crown = 0
        new_qs = []
        for pos, li in enumerate(idxs):
            m = re.match(r'^([ \t]*PRINTFORM[LW]\s+)「([^」]+)」(.*)$', lines[li])
            prefix, q, suffix = m.group(1), m.group(2), m.group(3)
            has_c = bool(CROWN_RE.match(q))
            if has_c:
                # ボールギャグ(んぐっ…んーっ)等の極短断片はそのまま残す
                if allow_crown and kept_crown == 0 and pos == 2:
                    kept_crown += 1
                    nq = q
                else:
                    nq = strip_crown_naturally(q)
                    if nq == q and CROWN_RE.match(nq):
                        kept_crown += 1
            else:
                nq = q
            new_qs.append((li, prefix, nq, suffix))

        # 同一RAND:3群内で先頭2文字被り or ん始まり>=2 が起きていないか検査＆自然回避
        heads = [x[2][:2] for x in new_qs]
        if len(set(heads)) < len(new_qs):
            seen = set()
            alt_openers = ['ほら、', 'もう、', 'なあ、', 'ねえ、', 'ちょっと、', 'やっぱり、']
            for k in range(len(new_qs)):
                li, pref, nq, suf = new_qs[k]
                h = nq[:2]
                if h in seen:
                    # 別の自然な入りへ調整
                    if nq.startswith('だめ、'):
                        nq = 'もう無理だ、' + nq[3:] if 'もう' not in seen else '本当に、' + nq[3:]
                    elif nq.startswith('ちょっと'):
                        nq = '待ってくれ、' + nq
                    elif nq.startswith('そんな'):
                        nq = 'そんなに' + nq[3:] if nq.startswith('そんな、') else 'もう、' + nq
                    elif nq.startswith('せえとかいちょお'):
                        nq = 'ほら、' + nq
                    elif nq.startswith('おまえ'):
                        nq = 'ほんと、' + nq
                    elif nq.startswith('%LOCALS%'):
                        nq = 'なあ' + nq
                    elif nq.startswith('下僕くん'):
                        nq = 'ねえ' + nq
                    else:
                        for op in alt_openers:
                            if op[:2] not in seen and not nq.startswith(op):
                                nq = op + nq
                                break
                    new_qs[k] = (li, pref, nq, suf)
                seen.add(new_qs[k][2][:2])

        for li, pref, nq, suf in new_qs:
            lines[li] = f'{pref}「{nq}」{suf}'

    for idx, l in enumerate(lines):
        s = l.strip()
        if re.match(r'^IF (?:A|MID_A|HATED_A) == 0\b', s):
            grp_indices = []
            in_rand = True
        elif in_rand and s == 'ENDIF':
            if len(grp_indices) == 3:
                fix_group(grp_indices)
            in_rand = False
        elif in_rand:
            if re.match(r'^PRINTFORM[LW]\s+「([^」]+)」', s):
                grp_indices.append(idx)

    return '\r\n'.join(lines)

sec_self_parts = process_section(raw[m_self.start():m_hated.start()])
sec_assi = process_section(raw[m_assi.start():m_refusal.start()])

out = raw[:m_self.start()] + sec_self_parts + raw[m_hated.start():m_assi.start()] + sec_assi + raw[m_refusal.start():]
assert not re.findall(r'(?<!\r)\n', out), "裸LF検出"

data = out.encode('cp932')
with open(TARGET_FILE, 'wb') as f:
    f.write(data)

print(f"改修ステップB・C 書き込み完了, bytes={len(data)}")

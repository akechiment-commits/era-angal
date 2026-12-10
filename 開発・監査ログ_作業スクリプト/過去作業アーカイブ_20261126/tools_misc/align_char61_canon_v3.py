import re
import shutil
from collections import Counter

SRC = 'ERB/CHAR/CHAR_61_鶴海ひまり_新設.ERB'
BAK = 'tools/backups/CHAR_61_鶴海ひまり_新設_v2_before_canon_v3.ERB'
shutil.copyfile(SRC, BAK)

raw = open(SRC, 'rb').read()
assert b'\r\n' in raw
text = raw.decode('cp932')
lines = text.split('\r\n')

# Helper to get/set dialogue inside PRINTFORM[LW]? 「...」
LINE_RE = re.compile(r'^(\s*PRINTFORM[LW]?\s+「)(.*)(」\s*)$')

def get_dlg(idx1):
    m = LINE_RE.match(lines[idx1 - 1])
    assert m, f'Line {idx1} is not a quoted dialogue line: {lines[idx1-1]}'
    return m.group(2)

def set_dlg(idx1, new_s):
    m = LINE_RE.match(lines[idx1 - 1])
    assert m, f'Line {idx1} is not a quoted dialogue line'
    lines[idx1 - 1] = m.group(1) + new_s + m.group(3)

# =====================================================================
# 1. EXACT LINE FIXES: clipped starts, ぞおし, えぞお/れぞお/ちゃえ,
#    だのだあ, 骨抜き, よろしくな, ありがとな, 見ろよ, どうしてだよ,
#    あったかくてあったかい, ね、, うだあ, のにい, volitional+な, 反則
# =====================================================================

# 1a. Fix 11 clipped lines from Pass 1
set_dlg(1552, 'うあああ～っ！？ み、見るな下僕くん、これは夢だ、ただの朝露なのだあっ！ ……うう、夜中に起きるのが怖くて我慢してたら……笑うなよっ！')
set_dlg(2274, 'あったかいなあ、下僕くん♪ もし夜中に目が覚めたら、そのときは遠慮なく私を起こしてくれ……待ってるからなあ♪')
set_dlg(3184, 'うあああ～っ！？ ちょ、ちょっと待ってくれ下僕くん、その声、本当に私なのかあ！？ ……うう、恥ずかしくて死にそうだけど、おまえだけの秘密だぞお……っ')
set_dlg(5899, '%LOCALS%の匂いがすごく近くて頭がくらくらするぞおっ……んっ、こくん……うう、顔が見られないっ！')
set_dlg(6057, '%LOCALS%が一生懸命動かしてくれるたび、すごく熱くなって恥ずかしい声が出ちゃうぞおっ……！')
set_dlg(6101, '%LOCALS%が可愛い声を上げるたび、こっちまで夢中になっちゃうじゃないかっ！ ちょ、ちょっと、締めつけすぎだぞおっ！')
set_dlg(6564, '%LOCALS%の手つきが優しくて、だんだん気持ちよくなってきちゃったぞお♪ 下僕くん、寝そうになったら起こしてくれっ♪')
set_dlg(6593, '%LOCALS%にこうしてお世話してもらえるなんて贅沢だなあ♪ ありがとうね、なんだかお姫様になった気分だぞお♪')
set_dlg(6659, 'あったかい手だなあ%LOCALS%♪ 普段はみんなを引っ張る役だから、こうしてよしよしされると胸がいっぱいになるぞお♪')
set_dlg(7409, 'また変な声が出ちゃった……っ！ もうやめてくれ、こっちを見るなっ……！')
set_dlg(7452, '後ろがびくびく止まらないっ……！ 息が、できない……っ、離れろっ……！')

# 1b. Fix all 10 ぞおし typos (replace with canon よおし / よ～し / よしっ)
zooshi_map = {
    1446: ('ぞおし', 'よおし'),
    1472: ('ぞおし', 'よ～し'),
    3247: ('ぞおし', 'よおし'),
    3272: ('ぞおし、出発なのだあっ☆ 下僕くん、今日はおまえを私専属のガイドさんに任命するぞお、張り切って案内しろよな♪',
           'よ～し、出発なのだあっ☆ 下僕くん、今日はおまえを私専属のガイドさんに任命するぞお、張り切って案内してくれ♪'),
    3359: ('ぞおし', 'よおし'),
    3368: ('ぞおし、気合を入れていくぞお！ 負ける気はさらさらないのだあ、見てろよなっ♪',
           'よおし、気合を入れていくぞお！ 負ける気はさらさらないのだあ、しっかり見ててくれっ♪'),
    3421: ('ぞおし', 'よしっ'),
    6538: ('ぞおし', 'よ～し'),
    6670: ('ぞおし', 'よおし'),
    6827: ('ぞおし、今日は思いっきり楽しむぞお%LOCALS%っ♪ 下僕くんもカメラ係よろしくな、とびっきりの思い出を作るのだあっ☆',
           'よ～し、今日は思いっきり楽しむぞお%LOCALS%っ♪ 下僕くんもカメラ係をよろしく頼むぞお、とびっきりの思い出を作るのだあっ☆'),
}
for ln, (old, new) in zooshi_map.items():
    s = get_dlg(ln)
    assert old in s, f'L{ln} missing {old}: {s}'
    set_dlg(ln, s.replace(old, new, 1))

# 1c. Fix all 10 えぞお / れぞお / ちゃえ typos & non-canon imperatives
ezoo_map = {
    1437: ('いつでも言えぞお♪', 'いつでも言ってくれ♪'),
    4425: ('下僕くん、見ろよ%LOCALS%のとろけた顔っ♪ せえとかいちょおの腰使い、存分に味わってイっちゃえぞおっ♪',
           '下僕くん、見てくれ%LOCALS%のとろけた顔っ♪ せえとかいちょおの腰使い、存分に味わうがいいのだあっ♪'),
    4667: ('んんっ……！ ほら%LOCALS%、私に全部任せて気持ちよくなれぞお♪ 一緒に天国まで飛んでいこうぜっ♪',
           'んんっ……！ ほら%LOCALS%、私に全部任せて気持ちよくなるのだあ♪ 一緒に天国まで飛んでいこう♪'),
    4755: ('そのまま私のお尻でたっぷり気持ちよくなっちゃえぞおっ♪',
           'そのまま私のお尻でたっぷり気持ちよくなるのだあっ♪'),
    4773: ('遠慮しないでどんどん声を出しちゃえぞお♪',
           '遠慮しないでどんどん声を出していいのだあ♪'),
    5356: ('下僕くんの前でみっともなく乱れちゃえぞお♪',
           '下僕くんの前でたっぷり乱れてみせるのだあ♪'),
    5468: ('触りたくなったら言えぞお♪', '触りたくなったら言ってくれ♪'),
    6128: ('私の熱を全部味わっちゃえぞお♪', '私の熱を全部味わってほしいのだあ♪'),
    6475: ('%LOCALS%は気が利くなあ、見習えぞお♪', '%LOCALS%は気が利くなあ、少しは見習うのだあ♪'),
}
for ln, (old, new) in ezoo_map.items():
    s = get_dlg(ln)
    assert old in s, f'L{ln} missing {old}: {s}'
    set_dlg(ln, s.replace(old, new, 1))

# 1d. Fix all 9 だのだあ / んだのだあ inflection bugs
danoda_map = {
    2478: ('いいんだのだあ', 'いいのだあ'),
    2482: ('いけないんだのだあ', 'いけないのだあ'),
    3188: ('燃えそうだのだあ', '燃えそうなのだあ'),
    3565: ('奪われたんだのだあ', '奪われたのだあ'),
    3567: ('あんまりだのだあ', 'あんまりなのだあ'),
    4810: ('止まりそうだのだあっ', '止まりそうなのだあっ'),
    4932: ('壊れそうだのだあっ', '壊れそうなのだあっ'),
    5435: ('負けそうだのだあっ', '負けそうなのだあっ'),
    6387: ('出そうだのだあっ', '出そうなのだあっ'),
}
for ln, (old, new) in danoda_map.items():
    s = get_dlg(ln)
    assert old in s, f'L{ln} missing {old}: {s}'
    set_dlg(ln, s.replace(old, new, 1))

# 1e. Fix misc exact canon-0 expressions
misc_exact = {
    137:  ('どうしてだよ下僕くん', 'どうしてなのだあ、下僕くん'),
    1435: ('見ろよ下僕くん！', '見て見て、下僕くん！'),
    1494: ('ありがとな、下僕くん', 'ありがとう、下僕くん'),
    1695: ('完全に骨抜きにされちゃったぞお♪', 'すっかり夢中にさせられちゃったぞお♪'),
    1889: ('ね、もうすこしだけこうしていようぜ。', 'もう少しだけ、こうしていよう？ '),
    2185: ('見ろよその情けない顔！ いじめられて喜んでるのかあ、まったくこの変態下僕くんめっ♪ まあ、おまえを躾けられるのは私だけなんだから、ずっと私の足元にひざまずいてろよな♪',
           '見てみろその情けない顔！ いじめられて喜んでるのかあ、まったくこの変態下僕くんめっ♪ まあ、おまえを躾けられるのは私だけなのだから、ずっと私の足元にひざまずいているのだあ♪'),
    2239: ('また明日もいっぱい笑おうな♪', 'また明日もいっぱい笑おう、な♪'),
    2314: ('ふふ、すっかり骨抜きになっちゃったなあ、下僕くん♪', 'ふふ、すっかりメロメロになっちゃったなあ、下僕くん♪'),
    2522: ('よろしくな♪', 'これからもよろしく頼むぞお♪'),
    2659: ('こうして助け合っていこうな♪', 'こうして助け合っていこう、な♪'),
    3059: ('もっと近くにおいでよ♪', 'もっと近くにおいで♪'),
    3646: ('見ろよこの出来栄えっ！ 勉強は苦手でも、こういう実験みたいなのは楽しくて得意なのだあ♪ また一緒に作ろうな、下僕くん♪',
           '見てくれこの出来栄えっ！ 勉強は苦手でも、こういう実験みたいなのは楽しくて得意なのだあ♪ また一緒に作ろう、下僕くん♪'),
    4414: ('あったかくてあったかいじゃないかっ！ 下僕くん、私にこんな攻め役をさせるなんて反則だぞおっ！',
           'とろとろであったかいじゃないかっ！ 下僕くん、私にこんな攻め役をさせるなんてずるいぞおっ！'),
    5420: ('ほら、もっと声を出せよ♪', 'ほら、もっと声を聞かせてくれ♪'),
    5688: ('見てくれよ%LOCALS%のこの真っ赤な顔♪', '見てくれ%LOCALS%のこの真っ赤な顔♪'),
    6477: ('ありがとな♪', 'ありがとう♪'),
    6486: ('見てくれよ下僕くん、', '見て見て下僕くん、'),
    6771: ('いつでも甘えに来いよなっ♪', 'いつでも甘えにおいでっ♪'),
    6862: ('もっとこっちへ顔を出せよな♪', 'もっとこっちへ顔を近づけてくれ♪'),
    # 8 うだあ lines
    1995: ('遊びはどうだあ？', '遊びはどうだ？'),
    4140: ('後ろまでとろけちゃいそうだあ……っ♪ 下僕くん、%LOCALS%が上手すぎて私もうダメなのだあっ♪',
           '後ろまでとろけちゃいそうなのだあ……っ♪ 下僕くん、%LOCALS%が上手すぎて私もう駄目だぞおっ♪'),
    4249: ('頭が真っ白になっちゃいそうだあ……♪', '頭が真っ白になっちゃいそうなのだあ……♪'),
    5510: ('耳から溶けそうだあ……♪', '耳から溶けちゃいそうなのだあ……♪'),
    5554: ('頭がとろけそうだあ……♪', '頭がとろけそうなのだあ……♪'),
    6064: ('このまま溶けちゃいそうだあ……♪', 'このまま溶けちゃいそうなのだあ……♪'),
    6308: ('%LOCALS%、どうだあ？', '%LOCALS%、どうだ？'),
    6569: ('すごく優しくてとろけそうだあ……♪', 'すごく優しくてとろけそうなのだあ……♪'),
    # 5 のにい lines
    889:  ('はずだったのにいっ！', 'はずだったのに～っ！'),
    3449: ('紙一重だったのにい！', '紙一重だったのに～！'),
    4346: ('下僕くんも見てるのにいっ！', '下僕くんも見てるのにっ！'),
    4392: ('使う場所じゃないのにいっ！', '使う場所じゃないのにっ！'),
    7225: ('下僕くんも見てるのにいっ！', '下僕くんも見てるのに～っ！'),
    # Reduce 反則 (keep L1900 and L2918 only; rewrite other 17 — L4414 already done above)
    2045: ('こんなに気持ちいいの、反則だぞお下僕くん……♪', 'こんなに気持ちいいの、ずるいぞお下僕くん……♪'),
    3933: ('こんなふうに弄るなんて反則だぞお……っ', 'こんなふうに弄るなんて卑怯だぞお……っ'),
    4313: ('これ反則なくらい気持ちいいぞおっ♪', 'これ信じられないくらい気持ちいいぞおっ♪'),
    4467: ('反則なくらい上手なのだあっ♪', '驚くくらい上手なのだあっ♪'),
    4535: ('感じ合うなんて、反則だぞお%LOCALS%♪', '感じ合うなんて、ずるいぞお%LOCALS%♪'),
    5240: ('攻めるなんて反則だぞおっ……！', '攻めるなんて卑怯だぞおっ……！'),
    5320: ('そっちまで攻めるなんて反則だぞおっ……', 'そっちまで攻めるなんて卑怯だぞおっ……'),
    5512: ('%LOCALS%、反則だぞおっ♪', '%LOCALS%、ずるいぞおっ♪'),
    5523: ('恥ずかしい繋がり方、反則だぞおっ！', '恥ずかしい繋がり方、耐えられないぞおっ！'),
    5969: ('こんなの反則だぞお%LOCALS%っ！', 'こんなの卑怯だぞお%LOCALS%っ！'),
    6053: ('ちょっと、これは反則だっ！', 'ちょっと、これはずるいぞおっ！'),
    6332: ('締めつけてくるなんて反則だぞお%LOCALS%っ♪', '締めつけてくるなんてずるいぞお%LOCALS%っ♪'),
    6343: ('下僕くん、これは反則だぞおっ！', '下僕くん、これは卑怯だぞおっ！'),
    7007: ('そこは本当に反則だってば%LOCALS%っ！', 'そこは本当にずるいってば%LOCALS%っ！'),
    7029: ('深くまで来るなんて反則だぞお%LOCALS%っ！', '深くまで来るなんてやりすぎだぞお%LOCALS%っ！'),
    8008: ('急に顔を近づけて塞ぐなんて反則だっ……！', '急に顔を近づけて塞ぐなんて卑怯だぞおっ……！'),
    8203: ('強引に剥ぐのは反則なのだあっ！', '強引に剥ぐのは酷すぎるのだあっ！'),
}
for ln, (old, new) in misc_exact.items():
    s = get_dlg(ln)
    assert old in s, f'L{ln} missing {old}: {s}'
    set_dlg(ln, s.replace(old, new, 1))
set_dlg(1889, get_dlg(1889).replace('？  ', '？ '))

# =====================================================================
# 2. SYSTEMATIC CANON ALIGNMENT OVER ALL 2,026 DIALOGUE LINES
# =====================================================================

ze_counter = 0
kureyona_counter = 0
usodaro_counter = 0
arigatona_counter = 0
daro_counter = 0

stats = Counter()

for idx in range(1, len(lines) + 1):
    m = LINE_RE.match(lines[idx - 1])
    if not m:
        continue
    s = m.group(2)
    orig = s

    # --- 2a. Eliminate ALL 〜うぜ / 〜ぜ (clause-final) ---
    def repl_ze(match):
        global ze_counter
        stem = match.group(1)
        small_tsu = match.group(2) or ''
        punc = match.group(3)
        ze_counter += 1
        stats['ze'] += 1
        if punc in ('♪', '☆') or '♪' in s:
            choices = [
                f'{stem}{small_tsu}{punc}',
                f'{stem}、な{punc}',
                f'{stem}{punc}',
                f'{stem}かあ{punc}' if punc == '♪' else f'{stem}{small_tsu}{punc}',
            ]
            if 'イっちゃおう' in stem or 'いっちゃおう' in stem or 'おう' in stem[-2:]:
                choices = [f'{stem}{small_tsu}{punc}', f'{stem}、な{punc}', f'{stem}{punc}']
            return choices[ze_counter % len(choices)]
        elif punc in ('！', '!', 'っ'):
            choices = [f'{stem}{small_tsu}{punc}', f'{stem}、な{punc}']
            return choices[ze_counter % len(choices)]
        elif punc == '、':
            return f'{stem}、'
        else:
            choices = [f'{stem}{small_tsu}{punc}', f'{stem}、な{punc}']
            return choices[ze_counter % len(choices)]

    s = re.sub(r'([あ-んァ-ヶ一-龥ー]+う)ぜ([っッ]?)($|[。！？!?、♪♡♥☆…])', repl_ze, s)

    # --- 2b. Eliminate ALL 〜くれよな / 〜くれよ ---
    def repl_kureyona(match):
        global kureyona_counter
        prefix = match.group(1)
        small_tsu = match.group(2) or ''
        punc = match.group(3)
        kureyona_counter += 1
        stats['kureyona'] += 1
        has_nodaa = ('のだあ' in s)
        has_zoo = ('ぞお' in s)
        is_question = (punc in ('？', '?'))
        is_neg = s[:match.start()].endswith('ない')

        if not prefix:
            return f'くれ{small_tsu}{punc}'

        if is_question:
            if is_neg:
                opts = [f'{prefix}ね？', f'{prefix}くれ、な？']
            else:
                opts = [f'{prefix}ね？', f'{prefix}くれ、な？', f'{prefix}くれ？']
            return opts[kureyona_counter % len(opts)]

        if is_neg:
            opts = [f'{prefix}くれ{small_tsu}{punc}', f'{prefix}ね{punc}']
            if not has_nodaa:
                opts.append(f'{prefix}ほしいのだあ{small_tsu}{punc}')
            return opts[kureyona_counter % len(opts)]

        opts = []
        if not has_nodaa:
            opts.append(f'{prefix}ほしいのだあ{small_tsu}{punc}')
        opts.append(f'{prefix}くれ{small_tsu}{punc}')
        if punc in ('♪', '☆', '…', '') or '♪' in s:
            opts.append(f'{prefix}ね{punc}')
        if not has_zoo and punc != '、':
            opts.append(f'{prefix}ほしいぞお{small_tsu}{punc}')
        if punc in ('♪', '！', '!', ''):
            opts.append(f'{prefix}くれ、な{punc}')
        return opts[kureyona_counter % len(opts)]

    s = re.sub(r'([てで]?)くれよな([っッ]?)($|[。！？!?、♪♡♥☆…])', repl_kureyona, s)
    if re.search(r'くれよ(?![お])', s):
        s = re.sub(r'([てで]?)くれよ([っッ]?)($|[。！？!?、♪♡♥☆…])', r'\1くれ\2\3', s)
        stats['kureyo'] += 1

    # --- 2c. Eliminate ALL 〜しろよな / 〜ろよな / 〜なよな / 〜えよな ---
    if 'しろよな' in s:
        stats['shiroyona'] += 1
        if '感謝しろよな' in s:
            s = s.replace('感謝しろよな', '感謝するのだあ' if 'のだあ' not in s else '感謝してくれ')
        elif '奉仕しろよな' in s:
            s = s.replace('奉仕しろよな', '奉仕するのだあ')
        elif '弁償しろよな' in s:
            s = s.replace('弁償しろよな', '弁償してくれ')
        else:
            s = s.replace('しろよな', 'してくれ')

    if 'ろよな' in s:
        stats['royona'] += 1
        s = s.replace('待ってろよな', '待っててくれ')
        s = s.replace('見てろよな', '見ててくれ')
        s = s.replace('じっとしてろよな', 'じっとしててくれ')
        s = s.replace('大人しくしてろよな', '大人しくしててくれ')
        s = s.replace('覚えてろよな', '覚えておくのだあ')
        s = re.sub(r'てろよな', 'ててくれ', s)
        s = re.sub(r'でろよな', 'でてくれ', s)
        s = re.sub(r'ろよな', 'てくれ', s)

    if 'なよな' in s:
        stats['nayona'] += 1
        s = s.replace('なよな', 'なよ')

    eyona_map = [
        ('私に頼めよな', '私に頼んでくれ'),
        ('こっちを向けよな', 'こっちを向いてくれ'),
        ('ちゃんと味わえよな', 'ちゃんと味わってくれ'),
        ('頑張れよな', '頑張るのだあ'),
        ('もっとこっちへ寄れよな', 'もっとこっちへ寄ってくれ'),
        ('言えよなっ♪', '言ってくれっ♪'),
        ('言えよなっ', '言ってくれっ'),
        ('言えよな', '言ってくれ'),
    ]
    for old, new in eyona_map:
        if old in s:
            s = s.replace(old, new)
            stats['eyona'] += 1

    # --- 2d. Eliminate ALL 嘘だろ / うそだろ / 冗談だろ ---
    if re.search(r'(嘘|うそ|冗談)[、…]?だろ(?![うお])', s):
        def repl_uso(match):
            global usodaro_counter
            word = match.group(1)
            sep = match.group(2) or ''
            usodaro_counter += 1
            stats['usodaro'] += 1
            if word == '冗談':
                return '冗談だろう'
            if sep:
                return f'{word}{sep}だろう'
            after = s[match.end():match.end()+2]
            if after.startswith('、'):
                opts = ['嘘だろう', '嘘だよなあ', '嘘っ', '嘘だ']
                return opts[usodaro_counter % len(opts)]
            elif after.startswith('%'):
                return '嘘だろう'
            else:
                opts = ['嘘だろう', '嘘だよなあ']
                return opts[usodaro_counter % len(opts)]
        s = re.sub(r'(嘘|うそ|冗談)([、…]*)だろ(?![うお])', repl_uso, s)

    # --- 2e. Eliminate ALL ねえ (calling out, canon=0) ---
    if 'ねえ' in s:
        stats['nee'] += 1
        s = s.replace('……ねえ、', '……なあ、')
        s = s.replace('……っ、ねえ、', '……っ、なあ、')
        s = s.replace('♪ ねえ、', '♪ なあ、')
        s = s.replace('♪ ねえ下僕くん、', '♪ なあ下僕くん、')
        s = s.replace('？ ねえ下僕くん、', '？ なあ下僕くん、')
        s = s.replace('。ねえ下僕くん、', '。なあ下僕くん、')
        s = s.replace('！ ねえ下僕くん、', '！ なあ下僕くん、')
        s = s.replace('？ ねえ、', '？ なあ、')
        if s.startswith('ねえ、下僕くん'):
            s = s.replace('ねえ、下僕くん', 'なあ、下僕くん', 1)
        elif s.startswith('ねえ、'):
            s = s.replace('ねえ、', 'なあ、', 1)
        elif s.startswith('ねえ下僕くん、'):
            s = s.replace('ねえ下僕くん、', 'なあ下僕くん、', 1)
        s = s.replace('ねえ', 'なあ')

    # --- 2f. Eliminate ALL ありがとうな (canon=0) ---
    if 'ありがとうな' in s:
        def repl_ari(match):
            global arigatona_counter
            arigatona_counter += 1
            stats['arigatona'] += 1
            opts = ['ありがとう', 'ありがとうなあ', 'ありがとうね', 'ありがとう']
            return opts[arigatona_counter % len(opts)]
        s = re.sub(r'ありがとうな(?!あ)', repl_ari, s)

    # --- 2g. Eliminate ALL katakana ダメ (canon=0) -> 駄目 ---
    if 'ダメ' in s:
        stats['dame_kata'] += 1
        s = s.replace('ダメ', '駄目')

    # --- 2h. Convert standalone いやだ (canon=0) -> 嫌だ (canon=14) ---
    if 'いやだ' in s:
        stats['iyada'] += 1
        s = re.sub(r'いやだ(?!から)', '嫌だ', s)

    # --- 2i. Soften remaining masculine 〜だろ(?![うお]) -> 〜だろお / 〜だろう ---
    if re.search(r'だろ(?![うお])', s):
        def repl_daro(match):
            global daro_counter
            daro_counter += 1
            stats['daro_soft'] += 1
            opts = ['だろお', 'だろう', 'だろお', 'だろう']
            return opts[daro_counter % len(opts)]
        s = re.sub(r'だろ(?![うお])', repl_daro, s)

    # Clean up any awkward punctuation
    s = s.replace('嘘っ、', '嘘っ……')
    s = s.replace('な、な', 'な')

    if s != orig:
        set_dlg(idx, s)

print('=== Replacement stats ===')
for k, v in sorted(stats.items()):
    print(f'  {k:15s}: {v}')

# =====================================================================
# 3. CHECK RAND:3 FIRST2 & N_START & DUPLICATES BEFORE WRITING
# =====================================================================
dlg_lines = []
for i, l in enumerate(lines, 1):
    m = LINE_RE.match(l)
    if m:
        dlg_lines.append((i, m.group(2)))

c_dup = Counter(s for _, s in dlg_lines)
dups = [(k, v) for k, v in c_dup.items() if v > 1]
print(f'\nTotal quoted lines: {len(dlg_lines)}, Internal duplicates: {len(dups)}')
for k, v in dups:
    print('  DUP:', v, k)

rand3_issues = []
for i in range(len(lines)):
    if re.search(r'SELECTCASE\s+RAND:3\b', lines[i]):
        grp = []
        j = i + 1
        while j < len(lines) and 'ENDSELECT' not in lines[j]:
            m = LINE_RE.match(lines[j])
            if m:
                grp.append((j + 1, m.group(2)))
            j += 1
        if len(grp) == 3:
            f2 = [s[:2] for _, s in grp]
            if len(set(f2)) < 3:
                rand3_issues.append(('first2_dup', grp))
            n_starts = sum(1 for _, s in grp if s.startswith('ん'))
            if n_starts >= 2:
                rand3_issues.append(('n_start>=2', grp))

print(f'RAND:3 issues: {len(rand3_issues)}')
for kind, grp in rand3_issues:
    print(f'  [{kind}]')
    for ln, s in grp:
        print(f'    L{ln}: {s[:60]}')

# Write back in CP932 + CRLF
out_text = '\r\n'.join(lines)
data = out_text.encode('cp932')
assert b'\r\n' in data
assert data.count(b'\n') == data.count(b'\r\n')
with open(SRC, 'wb') as f:
    f.write(data)
print(f'\nSuccessfully wrote {SRC} ({len(data)} bytes, CP932+CRLF).')

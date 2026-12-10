# -*- coding: utf-8 -*-
"""
Comprehensive audit script for CHAR_59_水嶌うしお_新設.ERB
Checks all rules from 口上作成手順書.md §10 and KOUJO_RULES_今回の学び.md §1〜§19.
"""
import re
import glob
from collections import Counter

ERB_PATH = r"c:\Users\guile\era-angal\ERB\CHAR\CHAR_59_水嶌うしお_新設.ERB"
CANON_PATH = r"c:\Users\guile\era-angal\tools\output\うしお.txt"
TENKOUSEI_PATH = r"c:\Users\guile\era-angal\tools\output\うしお_転校生.txt"
COM_PATH = r"c:\Users\guile\era-angal\ERB\CHAR\CHAR_59_水嶌うしお_COM.ERB"

raw_bytes = open(ERB_PATH, "rb").read()
text = raw_bytes.decode("cp932")

print("=== 1. ENCODING, CRLF, STRUCTURE, EMPTY SLOTS ===")
crlf_count = raw_bytes.count(b"\r\n")
lf_count = raw_bytes.count(b"\n")
print(f"CRLF count: {crlf_count}, LF count: {lf_count} (Match: {crlf_count == lf_count})")
assert crlf_count == lf_count, "Mixed line endings!"
assert "~" not in text, "Half-width tilde found!"
assert "「」" not in text, "Empty dialogue quotes found!"

# Check IF/ENDIF and SELECTCASE/ENDSELECT balance
if_cnt = len(re.findall(r"^\s*IF\b", text, flags=re.M))
endif_cnt = len(re.findall(r"^\s*ENDIF\b", text, flags=re.M))
sel_cnt = len(re.findall(r"^\s*SELECTCASE\b", text, flags=re.M))
endsel_cnt = len(re.findall(r"^\s*ENDSELECT\b", text, flags=re.M))
print(f"IF/ENDIF: {if_cnt}/{endif_cnt}, SELECTCASE/ENDSELECT: {sel_cnt}/{endsel_cnt}")
assert if_cnt == endif_cnt and sel_cnt == endsel_cnt

# Extract all spoken lines
dialogues = re.findall(r'PRINTFORM[LW]\s+「([^」]+)」', text)
narratives = [m.group(1) for m in re.finditer(r'PRINTFORM[LW]\s+([^「\r\n][^\r\n]*)', text)]
print(f"Total spoken dialogues: {len(dialogues)}, Total narrative lines: {len(narratives)}")

print("\n=== 2. DUPLICATES (INTERNAL & CROSS-CHARACTER) ===")
dup_internal = [k for k, v in Counter(dialogues).items() if v > 1]
print(f"Internal duplicate dialogues: {len(dup_internal)}")
for d in dup_internal[:10]:
    print("  DUP:", d)

other_lines = set()
for p in glob.glob(r"c:\Users\guile\era-angal\ERB\CHAR\CHAR_*_新設.ERB"):
    if "CHAR_59_" in p:
        continue
    t_other = open(p, "rb").read().decode("cp932")
    for q in re.findall(r'PRINTFORM[LW]\s+「([^」]+)」', t_other):
        if q:
            other_lines.add(q)
cross_dups = [d for d in dialogues if d in other_lines]
print(f"Cross-character duplicate dialogues: {len(cross_dups)}")

print("\n=== 3. RAND:3 GROUP DIVERSITY & 'ん' START CHECK ===")
# Group consecutive 3 PRINTFORMW inside IF A == 0 / ELSEIF A == 1 / ELSE or MID_A
rand_groups = re.findall(
    r'IF (?:MID_)?A == 0\r\n\s*PRINTFORM[LW]\s+「([^」]+)」\r\n\s*ELSEIF (?:MID_)?A == 1\r\n\s*PRINTFORM[LW]\s+「([^」]+)」\r\n\s*ELSE\r\n\s*PRINTFORM[LW]\s+「([^」]+)」',
    text
)
print(f"Total RAND:3 spoken groups: {len(rand_groups)}")
same_head2 = 0
n_over = 0
for idx, (q0, q1, q2) in enumerate(rand_groups, 1):
    h = [q0[:2], q1[:2], q2[:2]]
    if len(set(h)) < 3:
        same_head2 += 1
        if same_head2 <= 10:
            print(f"  RAND group #{idx} head2 collision: {h} -> {q0[:15]} / {q1[:15]} / {q2[:15]}")
    n_cnt = sum(1 for q in (q0, q1, q2) if q.startswith("ん"))
    if n_cnt >= 2:
        n_over += 1
        print(f"  RAND group #{idx} >=2 'ん' starts: {h}")
print(f"RAND:3 head2 collisions: {same_head2}, >=2 'ん' starts: {n_over}")

print("\n=== 4. FORBIDDEN PATTERNS (PARENTHESES, SYSTEM TERMS, PROPS, CLOTHES, PRONOUNS) ===")
parens = [d for d in dialogues if "（" in d or "）" in d or "(" in d or ")" in d]
print(f"Parentheses inside quotes: {len(parens)}")

forbidden_pronouns = ["あんた", "きみ", "お前", "おまえ", "貴様", "てめえ", "あたし", "ボク", "俺", "うち"]
for fp in forbidden_pronouns:
    hits = [d for d in dialogues if fp in d]
    # filter false positives like "おうち", "あたたかい", "あたり", "あなた", "きみ(=黄身/不気味)"
    real_hits = []
    for d in hits:
        if fp == "うち":
            # check standalone うち not part of おうち/うちの/今のうち/気持ち/見ないうち/そのうち/るうちに/いうちに
            if re.search(r'(?<![おの今気見るい])うち(?![の学校水で])', d):
                real_hits.append(d)
            continue
        if fp == "きみ" and ("不気味" in d or "気味" in d or "ときみた" in d):
            continue
        real_hits.append(d)
    if real_hits:
        print(f"  Pronoun '{fp}' hits: {len(real_hits)} -> {real_hits[:3]}")

forbidden_meta = [
    "調教", "コマンド", "パラメータ", "刻印", "素質", "経験値", "レベル", "モード", "リバース", "パートナーターン",
    "Ｃ感覚", "Ｖ感覚", "Ａ感覚", "Ｂ感覚", "Ｍ感覚", "鈍感", "敏感化",
    "バイブ", "ローター", "クリキャップ", "ニプルキャップ", "オナホール", "オナホ", "アナルビーズ",
    "ボールギャグ", "アイマスク", "浣腸", "プラグ", "ローション", "媚薬", "利尿剤", "コンドーム",
    "ペニバン", "クスコ", "オムツ", "ビデオカメラ",
    "服の上から", "服越し", "布越し", "下着越し", "着衣のまま", "服を着たまま", "制服のまま",
    "女の子同士で", "女性同士で", "ダメ",
]
for fm in forbidden_meta:
    hits = [d for d in dialogues if fm in d]
    if hits:
        print(f"  Forbidden term '{fm}': {len(hits)} hits -> {hits[:2]}")

print("\n=== 5. CANON ENDING & CLAUSE BOUNDARY VERIFICATION (§19.1) ===")
canon_lines = [re.sub(r'^\[\d+\]\s*', '', l.strip()) for l in open(CANON_PATH, encoding="utf-8") if l.strip() and not l.startswith("#")]
canon_lines = [re.sub(r'^[「『（](.*)[」』）]$', r'\1', l) for l in canon_lines]
canon_full = "\n".join(canon_lines)

# Check non-canon endings
non_canon_patterns = [
    (r'ぜ[！!？?♪☆…。」\s]*$', "〜ぜ"),
    (r'ぞ[！!？?♪☆…。」\s]*$', "〜ぞ"),
    (r'よな[！!？?♪☆…。」\s]*$', "〜よな"),
    (r'だよね[！!？?♪☆…。」\s]*$', "〜だよね"),
    (r'わよ[！!？?♪☆…。」\s]*$', "〜わよ"),
    (r'かしら[！!？?♪☆…。」\s]*$', "〜かしら"),
    (r'ですわ[！!？?♪☆…。」\s]*$', "〜ですわ"),
    (r'ますわ[！!？?♪☆…。」\s]*$', "〜ますわ"),
    (r'じゃん[！!？?♪☆…。」\s]*$', "〜じゃん"),
    (r'だもん[！!？?♪☆…。」\s]*$', "〜だもん"),
    (r'ちまう', "ちまう"),
    (r'やがる', "やがる"),
    (r'ですぅ', "ですぅ"),
    (r'ますぅ', "ますぅ"),
    (r'なさいよ', "なさいよ"),
]
for pat, label in non_canon_patterns:
    hits = [d for d in dialogues if re.search(pat, d)]
    if hits:
        print(f"  Non-canon ending '{label}': {len(hits)} hits -> {hits[:3]}")

# Check how many dialogues contain Ushio's signature 'の' / 'なの'
no_ending_cnt = sum(1 for d in dialogues if re.search(r'(なの|いの|るの|たの|うの|くの|すの|つの|むの|ぶの|ぐの|ぬの|るの|んの|の～|のっ|のね|の…|の♪|の☆|の！|の\?|の!|の？)', d))
print(f"Dialogues with Ushio '〜の/〜なの' pattern: {no_ending_cnt}/{len(dialogues)} ({no_ending_cnt/len(dialogues)*100:.1f}%)")

print("\n=== 6. PREFIX / EXCLAMATION BIAS CHECK (§19.2) ===")
exclam_prefixes = ("ひゃ", "あう", "あぁ", "んっ", "ん、", "んふ", "んひ", "ふあ", "はぁ", "はふ", "うう", "ひっ", "ひぃ", "あわわ", "えへへ", "ふふ", "あぐ", "ひぎ")
ex_cnt = sum(1 for d in dialogues if d.startswith(exclam_prefixes))
print(f"Overall exclamation/sigh prefix rate: {ex_cnt}/{len(dialogues)} ({ex_cnt/len(dialogues)*100:.1f}%)")

top_heads = Counter(d[:3] for d in dialogues).most_common(15)
print("Top 15 3-char openings:", top_heads)

# Check per major function
for fname in ["@KOJO_CASINO_SACRIFICE_K59", "@KOJO_CASINO_SACRIFICE_MID_K59", "@SELF_KOJO_ADD_K59", "@KOJO_ASSI_COM_K59", "@KOJO_HATED_ORGASM_K59"]:
    p_block = re.split(rf"^(?={fname}\b)", text, flags=re.M)[1]
    p_block = re.split(r"^@[A-Z0-9_]+", p_block[1:], flags=re.M)[0]
    f_diags = re.findall(r'PRINTFORM[LW]\s+「([^」]+)」', p_block)
    f_ex = sum(1 for d in f_diags if d.startswith(exclam_prefixes))
    print(f"  {fname:35s}: N={len(f_diags):3d}, exclam_prefix={f_ex:3d} ({f_ex/len(f_diags)*100:.1f}%)")

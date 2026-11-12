# -*- coding: utf-8 -*-
import sys
import re

file_path = "ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB"

with open(file_path, "rb") as f:
    lines = f.read().decode("cp932").splitlines()

# Whitelist of line numbers (1-indexed) or conditions where "団長" is genuinely appropriate:
# 1. Casino introductory determination
# 2. Engage ring proposal
# 3. Assistant appointment
# 4. Club activities / Deck battle
whitelist_keywords = [
    "専属応援団長兼、未来の奥さん",
    "世界一の応援団長になって、一生おまえを応援し続けるからな",
    "世界一の団長になって、一生おまえを応援し続けるからな",
    "チア部団長日滝ましろ、おまえのために粉骨砕身頑張るぞ",
    "チア団長日滝ましろ、おまえのために粉骨砕身頑張るぞ",
    "チア部の団長として、地下の観客たちにも",
    "チア部団長、命がけで応援してやるからな",
    "チア部団長の日滝ましろだ！"
]

cur_func = ""
modified_count = 0

new_lines = []
for i, line in enumerate(lines):
    if line.startswith("@"):
        cur_func = line.split()[0].rstrip(",")
    
    # If it's a comment or in CLUB / DECK_BATTLE, keep as is
    if line.strip().startswith(";") or cur_func in ["@KOJO_CLUB_K67", "@KOJO_DECK_BATTLE_K67"]:
        new_lines.append(line)
        continue

    # If it matches any whitelist keyword, keep
    if any(k in line for k in whitelist_keywords):
        new_lines.append(line)
        continue

    orig = line
    # Apply replacements to soften 団長 to 私/私の
    l = line
    l = l.replace("団長特製の", "私特製の")
    l = l.replace("団長特製・", "私特製・")
    l = l.replace("団長特製", "私特製")
    l = l.replace("団長の", "私の")
    l = l.replace("団長の手で", "私の手で")
    l = l.replace("団長が", "私が")
    l = l.replace("団長は", "私は")
    l = l.replace("団長に", "私に")
    l = l.replace("団長を", "私を")
    l = l.replace("団長も", "私も")
    l = l.replace("団長、", "私、")
    l = l.replace("団長として", "私として")
    l = l.replace("団長失格", "私、ダメダメ")
    l = l.replace("チアの団長が", "私が")
    l = l.replace("チアの団長も", "私も")
    l = l.replace("チアの団長は", "私は")
    l = l.replace("チアの団長に", "私に")
    l = l.replace("チアの団長をおまえ", "私をおまえ")
    l = l.replace("チア団長として", "私から")
    l = l.replace("チア団長日滝ましろ、", "私、")
    l = l.replace("チア団長日滝ましろ", "私")
    l = l.replace("チア団長", "私")
    l = l.replace("団長", "私")

    # Tone softenings where "私私" or odd grammar might result
    l = l.replace("私私の", "私の")
    l = l.replace("私私、", "私、")
    l = l.replace("私私が", "私が")
    l = l.replace("私私", "私")
    l = l.replace("私、私が", "私が")
    l = l.replace("私、私の", "私の")
    l = l.replace("私の私の", "私の")
    l = l.replace("私の私、", "私の")

    if l != orig:
        modified_count += 1
    new_lines.append(l)

new_content = "\r\n".join(new_lines) + "\r\n"
with open(file_path, "wb") as f:
    f.write(new_content.encode("cp932"))

d_cnt = new_content.count("団長")
c_cnt = new_content.count("チア")
print(f"Total modified lines: {modified_count}")
print(f"Final 団長 count: {d_cnt}")
print(f"Final チア count: {c_cnt}")

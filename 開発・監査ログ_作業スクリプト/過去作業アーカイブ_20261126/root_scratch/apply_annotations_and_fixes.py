# -*- coding: utf-8 -*-
import re

# 1. Load K68 headers
with open('scratch/k68_assi_com_utf8.txt', 'r', encoding='utf-8') as f:
    k68_text = f.read()

k68_headers = {}
for m in re.finditer(r'^[ \t]*CASE\s+(\d+)\b([^\n]*\n(?:[ \t]*;[^\n]*\n)*)', k68_text, re.MULTILINE):
    cnum = int(m.group(1))
    header = m.group(0)
    # Ensure header ends with newline and has proper indentation
    k68_headers[cnum] = header

print(f"Loaded {len(k68_headers)} headers from K68")

# 2. Updated dialogues for CASE 78 (母乳飲み: 飲まれる側) and CASE 79 (乳搾り: 母乳が出る状況)
c78_lines = [
    "「ひゃぅっ!?　ちゅーって吸わないでくれ……っ！　転校生くんが見てる前で飲まれるなんて恥ずかしいぞ……っ！」",
    "「うぅ……っ、%LOCALS%に母乳をゴクゴク飲まれちゃう……っ！　顔が真っ赤になっちゃうってば……！」",
    "「ま、待ってくれ……っ！　そんなに勢いよく吸われたら、胸の奥がきゅーって疼いて力が入らないぞ……っ！」",
    "「んぁっ……ふふ、%LOCALS%が美味しそうに飲んでくれるの……なんだかすっごく愛おしいぞ……♪」",
    "「あは……っ、転校生くんに見守られながら飲ませてあげるの……胸の奥が甘く蕩けてたまらないな……♪」",
    "「はぁ……っ、もっといっぱい飲んでくれ、%LOCALS%……っ、アタシの母乳、全部味わってほしいぞ……♪」"
]

c79_lines = [
    "「ひゃぅっ!?　胸をぎゅーって絞るなよぉ……っ！　転校生くん、母乳がピュッて飛んじゃったぞ……っ！」",
    "「うぅ……っ、%LOCALS%の手で絞り出されるたび……恥ずかしくて消えてなくなりたいってば……！」",
    "「ま、待ってくれ……っ！　そんなに揉み絞られたら、胸の先がジンジン熱くなっちゃうぞ……っ！」",
    "「んぁっ……ふふ、%LOCALS%に丁寧に搾り出されるの……胸の張りがいっきに軽くなって気持ちいいぞ……♪」",
    "「あは……っ、転校生くんの前で白い滴が溢れ出るの……すっごく背徳的でゾクゾクしちゃうな……♪」",
    "「はぁ……っ、もっと搾ってくれ、%LOCALS%……っ、アタシの胸、全部空っぽになるまで出してほしいぞ……♪」"
]

# 3. Load K67
target_file = 'ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB'
with open(target_file, 'r', encoding='cp932') as f:
    text = f.read()

func_start = text.find('@KOJO_ASSI_COM_K67')
func_end = text.find('\n@', func_start + 1)
func_body = text[func_start:func_end]

# Replace each CASE header and content if needed
count_header_replaced = 0
for cnum, new_header in k68_headers.items():
    # Match existing CASE cnum header in func_body
    # From CASE cnum up to IF ABL:9
    pattern = rf'(\t*CASE\s+{cnum}\b[^\n]*\n(?:[ \t]*;[^\n]*\n)*)(\t*IF\s+ABL:9\s*<=\s*2\b[\s\S]*?ENDIF\s*\n\t*ENDIF\s*\n)'
    m = re.search(pattern, func_body)
    if m:
        body_part = m.group(2)
        
        # If cnum is 78 or 79, replace body_part with new lines
        if cnum == 78:
            body_part = (
                "\t\tIF ABL:9 <= 2\n"
                "\t\t\tA = RAND:3\n"
                "\t\t\tIF A == 0\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[0]}\n"
                "\t\t\tELSEIF A == 1\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[1]}\n"
                "\t\t\tELSE\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[2]}\n"
                "\t\t\tENDIF\n"
                "\t\tELSE\n"
                "\t\t\tA = RAND:3\n"
                "\t\t\tIF A == 0\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[3]}\n"
                "\t\t\tELSEIF A == 1\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[4]}\n"
                "\t\t\tELSE\n"
                f"\t\t\t\tPRINTFORMW {c78_lines[5]}\n"
                "\t\t\tENDIF\n"
                "\t\tENDIF\n"
            )
        elif cnum == 79:
            body_part = (
                "\t\tIF ABL:9 <= 2\n"
                "\t\t\tA = RAND:3\n"
                "\t\t\tIF A == 0\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[0]}\n"
                "\t\t\tELSEIF A == 1\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[1]}\n"
                "\t\t\tELSE\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[2]}\n"
                "\t\t\tENDIF\n"
                "\t\tELSE\n"
                "\t\t\tA = RAND:3\n"
                "\t\t\tIF A == 0\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[3]}\n"
                "\t\t\tELSEIF A == 1\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[4]}\n"
                "\t\t\tELSE\n"
                f"\t\t\t\tPRINTFORMW {c79_lines[5]}\n"
                "\t\t\tENDIF\n"
                "\t\tENDIF\n"
            )
        
        # Format new header to ensure tab indent
        clean_header = new_header.strip('\r\n') + '\n'
        # ensure \t before CASE if not present
        if not clean_header.startswith('\t'):
            clean_header = '\t' + clean_header
        
        repl = clean_header + body_part
        func_body = func_body[:m.start()] + repl + func_body[m.end():]
        count_header_replaced += 1
    else:
        print(f"CASE {cnum} not matched in func_body!")

print(f"Total CASE headers replaced: {count_header_replaced} / {len(k68_headers)}")

# Put func_body back
text = text[:func_start] + func_body + text[func_end:]
with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.write(text)

print("Applied annotations and fixes successfully.")

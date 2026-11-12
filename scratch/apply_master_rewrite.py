# -*- coding: utf-8 -*-
import sys, re

# Import all blocks
sys.path.insert(0, 'scratch')
from gen_block1 import b1
from gen_block2 import b2
from gen_block3 import b3
from gen_block4 import b4

master_dict = {}
master_dict.update(b1)
master_dict.update(b2)
master_dict.update(b3)
master_dict.update(b4)

print(f"Total commands in master_dict: {len(master_dict)}")

target_file = 'ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB'
with open(target_file, 'r', encoding='cp932') as f:
    text = f.read()

func_start = text.find('@KOJO_ASSI_COM_K67')
func_end = text.find('\n@', func_start + 1)
func_body = text[func_start:func_end]

count_replaced = 0

for case_num, lines in master_dict.items():
    pattern = rf'(\t*CASE\s+{case_num}\b[^\n]*\n)(?:(?!\n\t*CASE\b|\n\t*ENDSELECT\b)[\s\S])*'
    match = re.search(pattern, func_body)
    if match:
        header_line = match.group(1)
        repl = (
            header_line +
            "\t\tIF ABL:9 <= 2\n"
            "\t\t\tA = RAND:3\n"
            "\t\t\tIF A == 0\n"
            f"\t\t\t\tPRINTFORMW {lines[0]}\n"
            "\t\t\tELSEIF A == 1\n"
            f"\t\t\t\tPRINTFORMW {lines[1]}\n"
            "\t\t\tELSE\n"
            f"\t\t\t\tPRINTFORMW {lines[2]}\n"
            "\t\t\tENDIF\n"
            "\t\tELSE\n"
            "\t\t\tA = RAND:3\n"
            "\t\t\tIF A == 0\n"
            f"\t\t\t\tPRINTFORMW {lines[3]}\n"
            "\t\t\tELSEIF A == 1\n"
            f"\t\t\t\tPRINTFORMW {lines[4]}\n"
            "\t\t\tELSE\n"
            f"\t\t\t\tPRINTFORMW {lines[5]}\n"
            "\t\t\tENDIF\n"
            "\t\tENDIF\n"
        )
        func_body = func_body[:match.start()] + repl + func_body[match.end():]
        count_replaced += 1
    else:
        print(f"CASE {case_num} not found!")

print(f"Total CASE replaced: {count_replaced} / {len(master_dict)}")

# Put func_body back
text = text[:func_start] + func_body + text[func_end:]
with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.write(text)

print("Master rewrite completed successfully.")

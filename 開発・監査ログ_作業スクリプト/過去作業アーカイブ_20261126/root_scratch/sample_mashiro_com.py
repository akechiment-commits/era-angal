# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/CHAR/CHAR_67_日滝ましろ_COM.ERB', 'rb') as f:
    text = f.read().decode('cp932')

lines = text.splitlines()

def show_com(com_num):
    print(f"=== COM {com_num} ===")
    target = f"IF SELECTCOM == {com_num}"
    for i, l in enumerate(lines):
        if target in l:
            for j in range(i, min(len(lines), i+30)):
                print(lines[j])
            break

show_com(301) # 会話
show_com(303) # スキンシップ
show_com(0)   # 愛撫

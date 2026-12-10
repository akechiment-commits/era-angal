# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/com_verification_table.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    line = line.strip()
    # Check lines where CSV is empty or differs significantly from COMF_NAME
    # ID  12: CSV='Ｅマッサージャ', COMF_NAME='Ｅマッサージャ', ...
    # ID  64: CSV='', COMF_NAME='３Ｐ', ...
    if "CSV=''" in line:
        print('CSV EMPTY:', line)

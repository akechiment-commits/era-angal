# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/com_verification_table.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    line = line.strip()
    # parse ID, CSV, COMF_NAME
    # ID   0: CSV='愛撫', COMF_NAME='愛撫', COMMENT='愛撫'
    parts = line.split("', ")
    id_part = parts[0].split(':')[0].strip()
    csv_part = parts[0].split("CSV='")[1]
    comf_part = parts[1].split("COMF_NAME='")[1]
    if comf_part and csv_part != comf_part:
        print(f'{id_part}: CSV="{csv_part}" vs COMF="{comf_part}"')

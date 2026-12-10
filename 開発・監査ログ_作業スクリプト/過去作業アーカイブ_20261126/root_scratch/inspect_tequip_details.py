# -*- coding: utf-8 -*-
import os

def search_text(path, keywords):
    with open(path, 'r', encoding='cp932', errors='replace') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        if any(k in l for k in keywords):
            print(f"{path}:{i+1}: {l.strip()}")

search_text('ERB/TRACHECK_調教チェック.ERB', ['TEQUIP:92', 'TEQUIP:58'])
search_text('ERB/COMF/COMF58.ERB', ['TEQUIP:92', 'TEQUIP:58', '@COM'])

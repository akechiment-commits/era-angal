# -*- coding: utf-8 -*-
import sys

def show_lines(fpath, start, end):
    print(f"=== {fpath} ({start}-{end}) ===")
    with open(fpath, 'rb') as f:
        lines = f.read().decode('cp932', errors='replace').splitlines()
    for i in range(start-1, min(end, len(lines))):
        print(f"{i+1}: {lines[i]}")

show_lines('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 170, 220)
show_lines('ERB/KOUJO/KOUJO_NINSIN.ERB', 1, 50)

# -*- coding: utf-8 -*-
import sys

def inspect_caller_context(fpath, line_no):
    print(f"=== {fpath}:{line_no} ===")
    with open(fpath, 'rb') as f:
        lines = f.read().decode('cp932', errors='replace').splitlines()
    start = max(1, line_no - 8)
    end = min(len(lines), line_no + 9)
    for i in range(start-1, end):
        prefix = ">>" if i+1 == line_no else "  "
        print(f"{prefix} {i+1}: {lines[i]}")

# 1. COM
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 88)
# 2. START/PARTNER
inspect_caller_context('ERB/LOCATION_EVENT_場所遭遇・パートナー選択.ERB', 551)
inspect_caller_context('ERB/SHOP_ショップ.ERB', 561)
# 3. END
inspect_caller_context('ERB/AFTERTRA_調教後処理.ERB', 29)
# 4. ORGASM
inspect_caller_context('ERB/SOURCE_ソース計算・口上呼び出し.ERB', 1609)

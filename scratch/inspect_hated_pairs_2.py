# -*- coding: utf-8 -*-
import sys

def inspect_caller_context(fpath, line_no):
    print(f"=== {fpath}:{line_no} ===")
    with open(fpath, 'rb') as f:
        lines = f.read().decode('cp932', errors='replace').splitlines()
    start = max(1, line_no - 6)
    end = min(len(lines), line_no + 7)
    for i in range(start-1, end):
        prefix = ">>" if i+1 == line_no else "  "
        print(f"{prefix} {i+1}: {lines[i]}")

# SHOOT, MILK
inspect_caller_context('ERB/SOURCE_ソース計算・口上呼び出し.ERB', 304)
inspect_caller_context('ERB/SOURCE_ソース計算・口上呼び出し.ERB', 343)
# UNDRESS
inspect_caller_context('ERB/USERCOM_コマンド一覧表示.ERB', 394)
# FAINT
inspect_caller_context('ERB/AFTERTRA_調教後処理.ERB', 49)
# NINSIN
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 184)
# MORNING
inspect_caller_context('ERB/SYSTEM_基本システム処理.ERB', 1413)
# APPOINT, LEAVE
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 312)
# REST
inspect_caller_context('ERB/SHOP_ショップ.ERB', 614)
# TAIKI
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 388)
# COUNTER
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 480)
# EVENTCOM
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 140)
# REFUSAL / CMDFAIL
inspect_caller_context('ERB/EVENT_K_コマンドイベント・口上連携.ERB', 207)

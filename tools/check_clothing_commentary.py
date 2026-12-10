#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_clothing_commentary.py
着衣系コマンド（COM 360-367, 381等）において、
「服越し」「布越し」「服の上から」「着衣のまま」などの
客観的状況解説・状態説明セリフを自動検知する恒久検証スクリプト。

使用方法:
  python tools/check_clothing_commentary.py [対象ファイル...]
  引数省略時は ERB/CHAR/ 以下の対象ファイルを検証
"""

import glob
import re
import sys

# 禁止する着衣状況解説パターン
CLOTHING_COMMENTARY_PATTERNS = [
    (re.compile(r'布越し'), '「布越し」: 状態説明・状況実況'),
    (re.compile(r'服越し'), '「服越し」: 状態説明・状況実況'),
    (re.compile(r'服の上から'), '「服の上から」: 状態説明・状況実況'),
    (re.compile(r'布の上から'), '「布の上から」: 状態説明・状況実況'),
    (re.compile(r'服を着たまま'), '「服を着たまま」: 状態説明・状況実況'),
    (re.compile(r'着衣のまま'), '「着衣のまま」: 状態説明・状況実況'),
    (re.compile(r'着衣で'), '「着衣で」: 状態説明・状況実況'),
    (re.compile(r'生地越し'), '「生地越し」: 状態説明・状況実況'),
    (re.compile(r'布地越し'), '「布地越し」: 状態説明・状況実況'),
    (re.compile(r'脱がしてくれないの'), '「脱がしてくれないの」: 着衣状況の確認・解説'),
    (re.compile(r'脱がされないまま'), '「脱がされないまま」: 着衣状況の解説'),
    (re.compile(r'脱ぎもしないで'), '「脱ぎもしないで」: 着衣状況の解説'),
]

def check_file(filepath):
    errors = []
    try:
        with open(filepath, 'r', encoding='cp932', errors='replace') as f:
            lines = f.readlines()
    except Exception as e:
        return [(0, f'ファイル読み込みエラー: {e}', '')]

    for idx, line in enumerate(lines):
        line_no = idx + 1
        stripped = line.strip()

        # 台詞行の検査 (PRINTFORMW, PRINTFORML, PRINTFORM)
        if re.match(r'^\s*PRINTFORM[WL]?\s+.*「', stripped):
            for pat, desc in CLOTHING_COMMENTARY_PATTERNS:
                if pat.search(stripped):
                    errors.append((line_no, desc, stripped))

    return errors

def main():
    if len(sys.argv) > 1:
        target_files = sys.argv[1:]
    else:
        target_files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB')

    total_errors = 0
    print('=====================================================')
    print('着衣系コマンド状況解説セリフ 自動検証 (check_clothing_commentary.py)')
    print('=====================================================')

    for f in target_files:
        errs = check_file(f)
        if errs:
            print(f'\n[FAIL] {f}: {len(errs)} 件の解説セリフを検出')
            for line_no, desc, content in errs:
                print(f'  L{line_no}: {desc}')
                print(f'    {content[:50]}...')
            total_errors += len(errs)

    print('-----------------------------------------------------')
    if total_errors > 0:
        print(f'検証結果: 計 {total_errors} 件のエラーが見つかりました。')
        sys.exit(1)
    else:
        print('検証結果: 対象ファイルにおいて着衣状況解説セリフは0件です（正常）。')
        sys.exit(0)

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_perspective_reversal.py
使役系コマンド（「〜させる」「入れさせる」）における
主客・視点逆転を自動検知する恒久検証スクリプト。

対象コマンド:
  CASE 65  : 助手を犯させる     (TARGETが挿入側、ASSIが受け手)
  CASE 90  : アナル愛撫させる   (TARGETが愛撫側、相手が受け手)
  CASE 193 : 正常位させる       (TARGETが挿入側、相手が受け手)
  CASE 194 : 後背位させる       (TARGETが挿入側、相手が受け手)
  CASE 204 : アナルに入れさせる (TARGETが挿入側、相手が受け手)
  CASE 381 : セックスさせる     (TARGETが挿入側、相手が受け手)
"""

import glob
import re
import sys

# 使役コマンド番号
CAUSATIVE_CASES = {
    65: '助手を犯させる (TARGET挿入 / ASSI受け)',
    90: 'アナル愛撫させる (TARGET愛撫 / 相手受け)',
    193: '正常位させる (TARGET挿入 / 相手受け)',
    194: '後背位させる (TARGET挿入 / 相手受け)',
    204: 'アナルに入れさせる (TARGET挿入 / 相手受け)',
    381: 'セックスさせる (TARGET挿入 / 相手受け)',
}

# 逆転を示す受動・被挿入・被愛撫表現（正規表現パターン）
PASSIVE_PATTERNS = [
    (re.compile(r'入ってきて'), '「入ってきて」: TARGETが挿入を要求・受け入れる逆転表現'),
    (re.compile(r'奥まで深く入ってくると|入ってくる.*(?:お腹|身体|奥)'), '「入ってくる」: TARGETに挿入される逆転表現'),
    (re.compile(r'(?:あたし|私)の中で.*受け止め'), '「あたし/私の中で受け止める」: TARGETが受け入れ側になっている逆転表現'),
    (re.compile(r'(?:奥深くを|奥を|後ろから|激しく)突かれ(?:る|て|た)'), '「突かれる」: TARGETが突かれる逆転表現'),
    (re.compile(r'(?:奥まで|腰を掴まれて)抉られ(?:る|て|た)'), '「抉られる」: TARGETが抉られる逆転表現'),
    (re.compile(r'指先で後ろをなぞられると'), '「なぞられる」: TARGETが愛撫される逆転表現 (CASE 90)'),
    (re.compile(r'後ろを優しくほぐされる'), '「ほぐされる」: TARGETがほぐされる逆転表現 (CASE 90)'),
    (re.compile(r'お尻に入ってきちゃう|お尻に入っちゃう'), '「お尻に入って〜」: TARGETのお尻に入れられている逆転表現 (CASE 204)'),
    (re.compile(r'(?:あたし|私)の中が.*(?:満たさ|いっぱいに)'), '「私の中が満たされる」: TARGETが注がれる逆転表現'),
]

def check_file(filepath):
    errors = []
    with open(filepath, 'r', encoding='cp932', errors='replace') as f:
        lines = f.readlines()

    in_causative = False
    curr_case = None
    in_assi_func = False

    for idx, line in enumerate(lines):
        line_no = idx + 1
        stripped = line.strip()

        # 関数スコープの判定
        if stripped.startswith('@KOJO_ASSI_COM'):
            in_assi_func = True
        elif in_assi_func and stripped.startswith('@'):
            in_assi_func = False

        # CASEの検出
        m = re.match(r'^\s*CASE\s+(\d+)', stripped)
        if m:
            curr_case = int(m.group(1))
            in_causative = (curr_case in CAUSATIVE_CASES)
        elif stripped.startswith('ENDSELECT') or stripped.startswith('@'):
            in_causative = False
            curr_case = None

        # 台詞行の検査 (PRINTFORMW, PRINTFORML, PRINTFORM)
        if in_causative and re.match(r'^\s*PRINTFORM[WL]?\s+.*「', stripped):
            for pat, desc in PASSIVE_PATTERNS:
                if pat.search(stripped):
                    errors.append((line_no, curr_case, desc, stripped))

            # 助手調教口上の1対1挿入・愛撫コマンドで「転校生くん」を相手として呼んでいるミス
            # （※調教者が傍らで見ている状況への言及を除く）
            if in_assi_func and curr_case in [90, 193, 194, 204, 381] and '転校生くん' in stripped:
                if '%LOCALS%' not in stripped and not any(k in stripped for k in ['見て', '見られ', '見守', '前で', '前だけど', '前なのに', '止めて']):
                    errors.append((line_no, curr_case, '助手調教の使役コマンドで「転校生くん」を挿入・愛撫相手として呼んでいる (%LOCALS%を使うべき)', stripped))

    return errors

def main():
    target_files = glob.glob('ERB/CHAR/CHAR_*_新設.ERB')
    if not target_files:
        target_files = glob.glob('ERB/CHAR/*.ERB')

    total_errors = 0
    print('=====================================================')
    print('使役系コマンド主客・視点逆転 自動検証 (check_perspective_reversal.py)')
    print('=====================================================')

    for f in target_files:
        errs = check_file(f)
        if errs:
            print(f'\n[FAIL] {f}: {len(errs)} 件の逆転・不整合を検出')
            for line_no, c_num, desc, content in errs:
                print(f'  L{line_no} [CASE {c_num}]: {desc}')
                print(f'    {content}')
            total_errors += len(errs)
        else:
            # print(f'[PASS] {f}')
            pass

    print('-----------------------------------------------------')
    if total_errors > 0:
        print(f'検証結果: 計 {total_errors} 件のエラーが見つかりました。')
        sys.exit(1)
    else:
        print('検証結果: すべての対象ファイルで使役系コマンドの主客・視点が正常です（エラー0件）。')
        sys.exit(0)

if __name__ == '__main__':
    main()

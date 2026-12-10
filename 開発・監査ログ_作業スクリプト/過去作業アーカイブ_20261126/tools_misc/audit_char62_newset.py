# -*- coding: utf-8 -*-
"""Comprehensive static, syntax, reachability, and voice audit for CHAR_62_黒森すず_新設.ERB."""

from collections import defaultdict
from pathlib import Path
import re
import sys

TARGET = Path("ERB/CHAR/CHAR_62_黒森すず_新設.ERB")


def main() -> int:
    raw = TARGET.read_bytes()
    lf_only = raw.count(b"\n") - raw.count(b"\r\n")
    text = raw.decode("cp932")
    lines = text.splitlines()
    print(f"Lines: {len(lines)}, bare LF: {lf_only}, CP932 decode: OK")

    cur_fn = "<top>"
    if_stack: list[int] = []
    sel_stack: list[int] = []
    fn_noncomment_first: dict[str, tuple[int, str]] = {}
    errors: list[str] = []
    warnings: list[str] = []
    seen_in_fn: dict[tuple[str, str], list[int]] = defaultdict(list)
    line_lengths: list[int] = []

    bad_fp = re.compile(r"(?<![下])僕|(?<![私])私(?![怨])|わたし|あたし|俺")
    bad_words = [
        "やがる", "やがっ", "やがれ", "ちまう", "ちまっ", "かよ", "だぜ", "うぜ", "ざまあ",
        "この子", "あの子", "ウフフ", "リバースモード",
        "パートナーターン", "ローター", "バイブ", "オナホール", "コンドーム",
        "クスコ", "スパンキング", "アイマスク", "ボールギャグ", "オムツ",
        "浣腸", "媚薬", "利尿剤", "クリキャップ", "ニプルキャップ", "搾乳機",
        "♥", "—", "剝", "~", "「（",
    ]
    spatial_check = ["前から", "後ろから", "同時に", "挟まれ"]

    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("@"):
            if if_stack:
                errors.append(f"{cur_fn}: unclosed IF at {if_stack}")
            if sel_stack:
                errors.append(f"{cur_fn}: unclosed SELECTCASE at {sel_stack}")
            if_stack.clear()
            sel_stack.clear()
            cur_fn = s.split()[0].rstrip(",")
            continue
        if not s or s.startswith(";"):
            continue
        if cur_fn not in fn_noncomment_first:
            fn_noncomment_first[cur_fn] = (idx, s)

        code = s
        in_q = False
        for k, ch in enumerate(s):
            if ch == '"':
                in_q = not in_q
            elif ch == ";" and not in_q:
                code = s[:k].strip()
                break
        if not code:
            continue

        tok = code.split()[0]
        if tok == "IF":
            if_stack.append(idx)
        elif tok == "ENDIF":
            if not if_stack:
                errors.append(f"Line {idx} ({cur_fn}): stray ENDIF")
            else:
                if_stack.pop()
        elif tok in ("ELSEIF", "ELSE"):
            if not if_stack:
                errors.append(f"Line {idx} ({cur_fn}): stray {tok}")
        elif tok == "SELECTCASE":
            sel_stack.append(idx)
        elif tok == "ENDSELECT":
            if not sel_stack:
                errors.append(f"Line {idx} ({cur_fn}): stray ENDSELECT")
            else:
                sel_stack.pop()

        if "PRINTFORMW 「」" in code or code in ("PRINTFORML", "PRINTFORMW"):
            errors.append(f"Line {idx} ({cur_fn}): empty slot -> {code}")

        if code.startswith(("PRINTFORMW 「", "PRINTFORML 「")):
            m = re.search(r"「(.*)」", code)
            dlg = m.group(1) if m else code
            line_lengths.append(len(dlg))
            if bad_fp.search(dlg):
                warnings.append(f"First-person issue line {idx} ({cur_fn}): {dlg}")
            for bw in bad_words:
                if bw in dlg:
                    warnings.append(f"Forbidden/item word [{bw}] line {idx} ({cur_fn}): {dlg}")
            for sp in spatial_check:
                if sp in dlg and "ASSI" in cur_fn:
                    warnings.append(f"Spatial [{sp}] line {idx} ({cur_fn}): {dlg}")
            if dlg.count("……") >= 4:
                warnings.append(f"Ellipsis>=4 line {idx} ({cur_fn}): {dlg}")
            if "（" in dlg or "）" in dlg:
                warnings.append(f"Parens inside quote line {idx} ({cur_fn}): {dlg}")
            seen_in_fn[(cur_fn, dlg)].append(idx)

    if if_stack:
        errors.append(f"{cur_fn}: unclosed IF at EOF {if_stack}")
    if sel_stack:
        errors.append(f"{cur_fn}: unclosed SELECTCASE at EOF {sel_stack}")

    print("Functions starting with RETURN 0:")
    for fn, (ln, st) in fn_noncomment_first.items():
        if st == "RETURN 0":
            print(f"  {fn} (line {ln})")

    dups = {k: v for k, v in seen_in_fn.items() if len(v) > 1}
    avg_len = sum(line_lengths) / len(line_lengths) if line_lengths else 0.0
    print(f"Total dialogue lines: {len(line_lengths)}, Avg length: {avg_len:.2f} chars")
    print(f"Errors: {len(errors)}, Warnings: {len(warnings)}, Same-fn Duplicates: {len(dups)}")
    for e in errors[:20]:
        print("  ERR:", e)
    for w in warnings[:60]:
        print("  WARN:", w)
    for k, v in list(dups.items())[:20]:
        print("  DUP:", k, v)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

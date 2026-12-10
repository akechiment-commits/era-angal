# build_hotori_date.py
# 使い方:
#   1. このチャット画面全体を Ctrl+A, Ctrl+C でコピーして「chat_log.txt」(UTF-8) に保存する
#   2. python build_hotori_date.py を実行する
#   -> ERB/CHAR/CHAR_70_神無月ほとり_デート新設.ERB が CP932 + CRLF で1個の完成ファイルとして生成されます！

import re
import sys
from pathlib import Path

TEMPLATE_PATH = Path("ERB/KOUJO/KOUJO_TEMPLATE_デート新設.ERB")
CHAT_LOG_PATH = Path("chat_log.txt")
OUTPUT_PATH = Path("ERB/CHAR/CHAR_70_神無月ほとり_デート新設.ERB")

def parse_blocks_from_erb(erb_text: str):
    """
    ERBテキストを「関数名 + 分岐パス」ごとの台詞リストに分解する。
    後から登場した修正版ブロックで自動的に上書きされる。
    """
    lines = erb_text.splitlines()
    func_name = None
    stack = []
    buckets = {}

    for line in lines:
        s = line.strip()
        m_func = re.match(r"^(@KOJO_DATE_\w+_K70)\b", s)
        if m_func:
            func_name = m_func.group(1)
            stack = []
            continue
        if not func_name:
            continue

        # 構造追跡（CASE / IF / ELSEIF / ELSE / ENDSELECT / ENDIF）
        if re.match(r"^(SELECTCASE|CASE|CASEELSE|IF|ELSEIF|ELSE)\b", s):
            code_part = s.split(";")[0].strip()
            if code_part.startswith("SELECTCASE"):
                stack.append(("SELECT", code_part))
            elif code_part.startswith("CASE"):
                # 直近のCASEを差し替え
                if stack and stack[-1][0] == "CASE":
                    stack.pop()
                stack.append(("CASE", code_part))
            elif code_part.startswith("IF "):
                stack.append(("IF", code_part))
            elif code_part.startswith("ELSEIF ") or code_part == "ELSE":
                if stack and stack[-1][0] in ("IF", "ELSEIF", "ELSE"):
                    stack.pop()
                stack.append(("ELSE", code_part))
        elif s.startswith("ENDSELECT"):
            while stack and stack[-1][0] != "SELECT":
                stack.pop()
            if stack:
                stack.pop()
        elif s.startswith("ENDIF"):
            if stack and stack[-1][0] in ("IF", "ELSEIF", "ELSE"):
                stack.pop()
        elif s.startswith("PRINTFORMW 「"):
            key = (func_name, tuple(x[1] for x in stack))
            buckets.setdefault(key, []).append(s)

    return buckets

def clean_line(s: str) -> str:
    """波ダッシュ等のCP932非互換文字と軽微な禁止語を最終浄化"""
    s = s.replace("\u301c", "\uff5e")  # 波ダッシュ -> 全角チルダ
    s = s.replace("\u2014", "\u2015")  # EMダッシュ -> ホリゾンタルバー
    s = s.replace("~", "～")
    # 念のためのSTRICT_JIKKYO残存クリーニング
    s = s.replace("延長戦の開始ッスよ", "まだ帰さないッスよ")
    s = s.replace("ここで愛し合うスリル、", "ここでこっそりくっつくの、")
    s = s.replace("スリルもたまには悪くない", "ハラハラするのもたまには悪くない")
    s = s.replace("たっぷり奉仕してあげる", "たっぷり甘やかしてあげる")
    s = s.replace("情熱的なご奉仕に", "情熱的なお返しに")
    return s

def main():
    if not CHAT_LOG_PATH.exists():
        print("エラー: chat_log.txt が見つかりません。チャット画面を全文コピーして chat_log.txt (UTF-8) に保存してください。")
        sys.exit(1)

    chat_text = CHAT_LOG_PATH.read_text(encoding="utf-8", errors="ignore")

    # チャット内の ```erb ... ``` コードブロックを出現順にすべて抽出
    code_blocks = re.findall(r"```erb\s*(.*?)```", chat_text, flags=re.DOTALL)
    if not code_blocks:
        # バッククォート無しでコピーされた場合は全文を走査
        code_blocks = [chat_text]

    # 出現順にパースして統合（後のやり直し・修正版が自動的に前の版を上書きする）
    merged_buckets = {}
    current_func = "@KOJO_DATE_COM_K70"
    for block in code_blocks:
        # 関数ヘッダが省略されている部分修正ブロックには直前の関数名を補完
        if not re.search(r"^@KOJO_DATE_\w+_K70\b", block, flags=re.MULTILINE):
            if "CASE 38\t; 自分の家（PLAYERの家）" in block and "GETBIT(TFLAG:722, 0)" in block:
                block = "@KOJO_DATE_RETURN_K70\nSELECTCASE ARG\n" + block + "\nENDSELECT"
            else:
                block = "@KOJO_DATE_COM_K70\nSELECTCASE ARG:1\n" + block + "\nENDSELECT"
        b = parse_blocks_from_erb(block)
        merged_buckets.update(b)

    # テンプレートの読み込み（[SKIPSTART] ～ [SKIPEND] の切り出し）
    if not TEMPLATE_PATH.exists():
        print(f"エラー: テンプレート {TEMPLATE_PATH} が見つかりません。")
        sys.exit(1)

    tpl_raw = TEMPLATE_PATH.read_bytes().decode("cp932")
    m_skip = re.search(r"\[SKIPSTART\]\r?\n(.*?)\r?\n\[SKIPEND\]", tpl_raw, flags=re.DOTALL)
    body = m_skip.group(1)

    # _K1 -> _K70 置換 & 先頭 RETURN 0 の解除
    body = body.replace("_K1", "_K70")
    body = body.replace("RETURN 0\t; ★執筆が終わったら削除\r\n", "")
    body = body.replace("RETURN 0\t; ★執筆が終わったら削除\n", "")
    body = re.sub(
        r"(@KOJO_DATE_NEWSET_K70[^\n]*\n;[^\n]*\n)RETURN 0\r?\n",
        r"\1",
        body,
    )

    # テンプレートの各スロットへ最新の台詞を流し込む
    out_lines = []
    func_name = None
    stack = []
    bucket_cursors = {}
    filled_count = 0
    empty_count = 0

    for line in body.splitlines():
        s = line.strip()
        m_func = re.match(r"^(@KOJO_DATE_\w+_K70)\b", s)
        if m_func:
            func_name = m_func.group(1)
            stack = []
            out_lines.append(line)
            continue

        if func_name:
            if re.match(r"^(SELECTCASE|CASE|CASEELSE|IF|ELSEIF|ELSE)\b", s):
                code_part = s.split(";")[0].strip()
                if code_part.startswith("SELECTCASE"):
                    stack.append(("SELECT", code_part))
                elif code_part.startswith("CASE"):
                    if stack and stack[-1][0] == "CASE":
                        stack.pop()
                    stack.append(("CASE", code_part))
                elif code_part.startswith("IF "):
                    stack.append(("IF", code_part))
                elif code_part.startswith("ELSEIF ") or code_part == "ELSE":
                    if stack and stack[-1][0] in ("IF", "ELSEIF", "ELSE"):
                        stack.pop()
                    stack.append(("ELSE", code_part))
            elif s.startswith("ENDSELECT"):
                while stack and stack[-1][0] != "SELECT":
                    stack.pop()
                if stack:
                    stack.pop()
            elif s.startswith("ENDIF"):
                if stack and stack[-1][0] in ("IF", "ELSEIF", "ELSE"):
                    stack.pop()
            elif s == 'PRINTFORMW 「」':
                key = (func_name, tuple(x[1] for x in stack))
                idx = bucket_cursors.get(key, 0)
                bucket_cursors[key] = idx + 1
                indent = line[: line.index("PRINTFORMW")]
                if key in merged_buckets and idx < len(merged_buckets[key]):
                    new_stmt = clean_line(merged_buckets[key][idx])
                    out_lines.append(indent + new_stmt)
                    filled_count += 1
                else:
                    out_lines.append(line)
                    empty_count += 1
                continue

        out_lines.append(line)

    out_text = "\r\n".join(out_lines) + "\r\n"
    out_bytes = out_text.encode("cp932")
    assert out_bytes.decode("cp932") == out_text, "CP932 round-trip failed!"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(out_bytes)
    print(f"完了: {OUTPUT_PATH} を生成しました！（充填: {filled_count} 枠 / 未充填: {empty_count} 枠 / {len(out_bytes):,} bytes）")

if __name__ == "__main__":
    main()
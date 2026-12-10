# ai_studio_code.py
import re
from pathlib import Path

LOG_PATH = Path("chat_log.txt")
OUT_LOCAL = Path("CHAR_69_神樹はじめ_デート新設.ERB")
OUT_GAME = Path(r"C:\Users\guile\era-angal\ERB\CHAR\CHAR_69_神樹はじめ_デート新設.ERB")

def is_erb_line(line: str) -> bool:
    s = line.strip()
    if not s:
        return True
    if s.startswith(("```", "---", "■", "###", "●", "※", "- ", "* ", "1.", "2.", "3.", "4.", "5.")):
        return False
    return s.startswith((
        ";", "@", "SELECTCASE", "CASE", "ENDSELECT",
        "IF ", "ELSEIF ", "ELSE", "ENDIF",
        "A = RAND:", "PRINTFORMW ", "RETURN ", "CALL ", "SIF "
    ))

def extract_erb_from(text: str, start_pos: int, stop_marker: str = None) -> str:
    sub = text[start_pos:]
    lines = []
    started = False
    for line in sub.splitlines():
        s = line.strip()
        if not started:
            if s.startswith((";", "@", "CASE ")):
                started = True
            else:
                continue
        if stop_marker and s.startswith(stop_marker):
            break
        if started and s and not is_erb_line(line):
            break
        lines.append(line.rstrip())
    return "\n".join(lines).strip()

def find_section_pos(text: str, anchor: str, target: str) -> int:
    a_pos = text.find(anchor)
    if a_pos == -1:
        raise ValueError(f"見出し '{anchor}' が chat_log.txt 内に見つかりません。")
    t_pos = text.find(target, a_pos)
    if t_pos == -1:
        raise ValueError(f"'{anchor}' の後に '{target}' が見つかりません。")
    return t_pos

def main():
    if not LOG_PATH.exists():
        raise FileNotFoundError(f"{LOG_PATH.resolve()} が見つかりません。")

    raw = LOG_PATH.read_text(encoding="utf-8", errors="ignore")

    header = (
        ";============================================================\n"
        "; 【重要】このゲームの登場人物は全員20歳以上の成人であり、\n"
        ";         自らの判断で責任を持って行動できる大人の女性です。\n"
        ";============================================================\n"
        "; 君咲学院 口上【デート新設】神樹はじめ（NO:69）\n"
        "; 配置先: ERB/CHAR/CHAR_69_神樹はじめ_デート新設.ERB\n"
        ";============================================================\n"
    )

    # 1. Batch 1 リライト版（入口 + GO + MOVE）
    p_b1 = find_section_pos(raw, "Batch 1 リライト版", "@KOJO_DATE_NEWSET_K69")
    go_and_head = extract_erb_from(raw, p_b1, "@KOJO_DATE_RETURN_K69")

    p_move = find_section_pos(raw, "Batch 1 リライト版", "@KOJO_DATE_MOVE_K69")
    move_part = extract_erb_from(raw, p_move, "@KOJO_DATE_COM_K69")

    # 2. Batch 2 リライト版（RETURN）
    p_b2 = find_section_pos(raw, "Batch 2 リライト版（第2部", "@KOJO_DATE_RETURN_K69")
    return_part = extract_erb_from(raw, p_b2)

    # 3. Batch 3 全面書き直し版（COM 300-301）
    p_b3 = find_section_pos(raw, "全面書き直し版", "@KOJO_DATE_COM_K69")
    com_300_301 = extract_erb_from(raw, p_b3)
    com_300_301 = re.sub(r"\nRETURN 0.*?\n", "\n", com_300_301, count=1)

    # 4. 完全修正版 Batch 4（COM 302-304）
    p_b4 = find_section_pos(raw, "完全修正版 Batch 4", "CASE 302")
    com_302_304 = extract_erb_from(raw, p_b4)

    # 5. 全面書き直し版 Batch 5-A（COM 309-320）
    p_b5a = find_section_pos(raw, "全面書き直し版 Batch 5-A", "CASE 309")
    com_309_320 = extract_erb_from(raw, p_b5a)

    # 6. Batch 5-B（COM 340-399）
    p_b5b = find_section_pos(raw, "Batch 5-B", "CASE 340 TO 342")
    com_340_399 = extract_erb_from(raw, p_b5b)

    # 7. 完全刷新版 Batch 6（COM 360-380）
    p_b6 = find_section_pos(raw, "完全刷新版 Batch 6", "CASE 360")
    com_360_380 = extract_erb_from(raw, p_b6)

    # 8. 全面リライト版 Batch 7（END + UFUFU_START）
    p_b7 = find_section_pos(raw, "全面リライト版 Batch 7", "@KOJO_DATE_END_K69")
    end_and_ufufu = extract_erb_from(raw, p_b7)

    full_text = "\n\n".join([
        header + go_and_head,
        return_part,
        move_part,
        com_300_301,
        com_302_304,
        com_309_320,
        com_340_399,
        com_360_380,
        end_and_ufufu,
    ]) + "\n"

    full_crlf = full_text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
    encoded = full_crlf.encode("cp932", errors="replace")

    slots = re.findall(r'PRINTFORMW 「(.*?)」', full_crlf)
    empty = [s for s in slots if s == ""]
    print(f"総スロット数: {len(slots)} / 2593, 空枠: {len(empty)}")

    OUT_LOCAL.write_bytes(encoded)
    print(f"保存完了(1): {OUT_LOCAL.resolve()} ({len(encoded):,} bytes)")

    if OUT_GAME.parent.exists():
        OUT_GAME.write_bytes(encoded)
        print(f"保存完了(2): {OUT_GAME.resolve()} ({len(encoded):,} bytes)")

if __name__ == "__main__":
    main()
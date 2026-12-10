# -*- coding: utf-8 -*-
"""
Assemble and apply CHAR_59_水嶌うしお_新設.ERB from DATA_PART1, DATA_PART2, DATA_PART3, ASSI_PART_A, ASSI_PART_B.
"""
import re
from scratch.gen_char59_part1 import DATA_PART1
from scratch.gen_char59_part2 import DATA_PART2
from scratch.gen_char59_part3 import DATA_PART3
from scratch.gen_char59_part4a import ASSI_PART_A
from scratch.gen_char59_part4b import ASSI_PART_B

ERB_PATH = r"c:\Users\guile\era-angal\ERB\CHAR\CHAR_59_水嶌うしお_新設.ERB"
BACKUP_PATH = r"c:\Users\guile\era-angal\tools\backups\CHAR59_before_shinsetsu_20261122\CHAR_59_水嶌うしお_新設.ERB"

def build_erb():
    raw = open(BACKUP_PATH, "rb").read().decode("cp932")

    # 1. Remove comment line "; FLAG:16000>=2は連続絶頂、未満は単発。未記入枠は PRINTFORMW 「」。"
    raw = raw.replace(
        "; FLAG:16000>=2は連続絶頂、未満は単発。未記入枠は PRINTFORMW 「」。",
        "; FLAG:16000>=2は連続絶頂、未満は単発。"
    )

    # 2. Fix viewpoint comments in @KOJO_ASSI_COM_K59
    comment_fixes = {
        "; ※【コマンド】対象がオナホールを持ち、助手（ふたなり時等）に使う奉仕":
            "; ※【コマンド】助手が対象（ふたなり時）の男根にオナホールを装着・解除する（対象受け）",
        "; ※【コマンド】キャラが助手の男根を手で愛撫する\r\n\t; ※【キャラ奉仕】\r\n\tCASE 191\t;手淫する":
            "; ※【コマンド】助手が対象の男根を手で愛撫する（COMF191）\r\n\t; ※【キャラ受け】助手に手淫される側（奉仕の30と混同注意）\r\n\tCASE 191\t;手淫する",
        "; ※【コマンド】キャラが助手の男根を胸で愛撫する\r\n\t; ※【キャラ奉仕】\r\n\tCASE 192\t;パイズリする":
            "; ※【コマンド】助手が胸で対象の男根を挟む（COMF192）\r\n\t; ※【キャラ受け】助手にパイズリされる側（奉仕の32と混同注意）\r\n\tCASE 192\t;パイズリする",
        "; ※【コマンド】対象が助手の髪を手で梳く":
            "; ※【コマンド】助手が対象の髪を手で梳く（COMF306・対象は梳かれる側）",
        "; ※【コマンド】対象が櫛で助手の髪を梳かす":
            "; ※【コマンド】助手が櫛で対象の髪を梳かす（COMF307・対象は梳かれる側）",
        "; ※【コマンド】対象が助手の頭を撫でる":
            "; ※【コマンド】助手が対象の頭を撫でる（COMF312・対象は撫でられる側）",
        "; ※【コマンド】対象が助手に髪を梳いてもらう":
            "; ※【コマンド】対象が助手の髪を梳く（COMF316・対象が梳く側）",
        "; ※【コマンド】対象が助手に頭を撫でてもらう":
            "; ※【コマンド】対象が助手の頭を撫でる（COMF318・対象が撫でる側）",
    }
    for old_c, new_c in comment_fixes.items():
        assert old_c in raw, f"Comment not found: {old_c}"
        raw = raw.replace(old_c, new_c, 1)

    # Combine all function data
    all_funcs = {}
    all_funcs.update(DATA_PART1)
    all_funcs.update(DATA_PART2)
    all_funcs.update(DATA_PART3)

    # Build @KOJO_ASSI_COM_K59 list in exact CASE order
    assi_cases = {**ASSI_PART_A, **ASSI_PART_B}
    assert len(assi_cases) == 144

    # Split into function blocks
    parts = re.split(r"^(?=@[A-Z0-9_]+)", raw, flags=re.M)
    new_parts = [parts[0]]

    for p in parts[1:]:
        m = re.match(r"^(@[A-Z0-9_]+)", p)
        fname = m.group(1)

        if fname in ("@KOJO_TEQUIP_ABLE_K59", "@KOJO_MESSAGE_COM_MASTER_59", "@KOJO_MESSAGE_COM_ASSI_59"):
            new_parts.append(p)
            continue

        if fname == "@KOJO_ASSI_COM_K59":
            # Fix header RETURN 0 and CALL AITE_YOBI, 0, ASSI -> CALL AITE_YOBI, 59, ASSI
            p = p.replace("@KOJO_ASSI_COM_K59\r\nRETURN 0\r\nCALL AITE_YOBI, 0, ASSI", "@KOJO_ASSI_COM_K59\r\nCALL AITE_YOBI, 59, ASSI", 1)
            # Fill each CASE
            for cnum, lines in assi_cases.items():
                pat = re.compile(rf"(\tCASE {cnum}\t;[^\r\n]+\r\n)(.*?)(\r\n\t(?:;[^\r\n]*\r\n\t)*CASE |\r\n\tCASEELSE)", re.S)
                m_case = pat.search(p)
                assert m_case, f"CASE {cnum} not found in @KOJO_ASSI_COM_K59"
                body = m_case.group(2)
                slots = re.findall(r'PRINTFORMW\s+「」', body)
                assert len(slots) == 6, f"CASE {cnum} has {len(slots)} slots"
                it = iter(lines)
                def repl_slot(match):
                    val = next(it)
                    return f"PRINTFORMW {val}"
                new_body = re.sub(r'PRINTFORMW\s+「」', repl_slot, body)
                p = p[:m_case.start(2)] + new_body + p[m_case.end(2):]
            assert p.count("「」") == 0, f"Remaining empty slots in @KOJO_ASSI_COM_K59: {p.count('「」')}"
            new_parts.append(p)
            continue

        assert fname in all_funcs, f"Function {fname} missing from data!"
        lines = all_funcs[fname]

        # Adjust RETURN 0 -> RETURN 1 or remove guard RETURN 0
        if fname == "@KOJO_CASINO_SACRIFICE_MID_K59":
            p = p.replace("#DIM MID_A\r\nRETURN 0\r\nSELECTCASE ARG", "#DIM MID_A\r\nSELECTCASE ARG", 1)
        elif fname == "@SELF_KOJO_ADD_K59":
            p = p.replace("RETURN 0\r\nIF TFLAG:13 == 19", "IF TFLAG:13 == 19", 1)
            # Replace each inner RETURN 0 before ENDIF with RETURN 1
            p = p.replace("ENDIF\r\nRETURN 0\r\nENDIF", "ENDIF\r\nRETURN 1\r\nENDIF")
        elif fname == "@KOJO_FAINT_K59":
            p = p.replace("ENDSELECT\r\nRETURN 0", "ENDSELECT\r\nRETURN 1", 1)
        elif fname in (
            "@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K59",
            "@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K59",
            "@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K59",
            "@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K59",
            "@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K59",
            "@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K59",
            "@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K59",
            "@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K59",
        ):
            p = p.replace("RETURN 0\r\nSELECTCASE ARG", "SELECTCASE ARG", 1)
            p = p.replace("ENDSELECT\r\nRETURN 0", "ENDSELECT\r\nRETURN 1", 1)
        elif fname == "@KOJO_TRAIN_MESSAGE_K59":
            p = p.replace("RETURN 0\r\nSELECTCASE SELECTCOM", "SELECTCASE SELECTCOM", 1)
            p = p.replace("ENDSELECT\r\nRETURN 0", "ENDSELECT\r\nRETURN 1", 1)
        elif fname == "@CHAR_UNAWARE_VIRGIN_59":
            p = p.replace("ENDIF\r\nRETURN 0", "ENDIF\r\nRETURN 1", 1)
        elif fname == "@TRAIN_MESSAGE_UNAWARE_VIRGIN_59":
            p = p.replace("RETURN 0\r\nIF TALENT:88 || TALENT:89", "IF TALENT:88 || TALENT:89", 1)
            p = p.replace("ENDIF\r\nRETURN 0", "ENDIF\r\nRETURN 1", 1)
        elif fname == "@COM310_K59":
            p = p.replace("RETURN 0\r\nIF TFLAG:18 >= 0", "IF TFLAG:18 >= 0", 1)
            p = p.replace("ENDIF\r\nRETURN 0", "ENDIF\r\nRETURN 1", 1)

        # Fill slots
        if fname == "@TRAIN_MESSAGE_UNAWARE_VIRGIN_59":
            slots = re.findall(r"PRINTFORML\s*$", p, flags=re.M)
            assert len(slots) == len(lines), f"{fname}: {len(slots)} != {len(lines)}"
            it = iter(lines)
            p = re.sub(r"PRINTFORML\s*$", lambda m: f"PRINTFORML {next(it)}", p, flags=re.M)
        elif fname.startswith("@TRAIN_MESSAGE_") or fname == "@KOJO_TRAIN_MESSAGE_K59":
            slots = re.findall(r'PRINTFORMW\s+「」', p)
            assert len(slots) == len(lines), f"{fname}: {len(slots)} != {len(lines)}"
            it = iter(lines)
            p = re.sub(r'PRINTFORMW\s+「」', lambda m: f"PRINTFORMW {next(it)}", p)
        else:
            slots = re.findall(r'PRINTFORMW\s+「」', p)
            assert len(slots) == len(lines), f"{fname}: {len(slots)} != {len(lines)}"
            it = iter(lines)
            p = re.sub(r'PRINTFORMW\s+「」', lambda m: f"PRINTFORMW {next(it)}", p)

        assert "「」" not in p, f"Empty slot left in {fname}"
        new_parts.append(p)

    full_text = "".join(new_parts)
    # Normalize CRLF
    norm = "\r\n".join(l.rstrip("\r") for l in full_text.split("\n"))
    assert "「」" not in norm, f"Empty slots remaining: {norm.count('「」')}"
    assert "~" not in norm, "Half-width tilde found!"
    data = norm.encode("cp932")
    with open(ERB_PATH, "wb") as f:
        f.write(data)
    print("Successfully built and wrote CHAR_59_水嶌うしお_新設.ERB! Bytes:", len(data))

if __name__ == "__main__":
    build_erb()

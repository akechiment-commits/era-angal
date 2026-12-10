#!/usr/bin/env python3
"""CLAUDE.md 絶対準拠：デート新設口上 並列執筆・監査・リライト run_workflow スクリプト

Antigravity の `run_workflow` ツールから実行することを想定した自己完結スクリプト。
（`python tools/kojo_date_workflow.py --self-test <char_no>` でパーサー・監査の単体テストも可能）

主な Args (run_workflow の Args JSON):
  char_no (int, required): 対象キャラ番号 (例: 68)
  mode (str): "write" (空枠を執筆, default) | "audit_rewrite" (既存台詞の監査＋NG行リライト)
  batches (list[str]): 対象バッチ ["1".."7"]。省略時は全バッチ。
      1: GO(332) + MOVE(72)
      2: RETURN(367)
      3: COM 300-301(309)
      4: COM 302-304(444)
      5: COM 309,311,313,320,340-342,370,390,393,399(439)
      6: COM 360,361,367,372,373,380(270)
      7: END(80) + UFUFU_START(280)
  chunk_size (int): 日常バッチの1執筆エージェントあたりの最大枠数 (default: 180)
  heavy_chunk_size (int): 後半/エロ帯(B5-B7)の1執筆エージェントあたりの最大枠数 (default: 55)
  prep_model (str): 事前調査エージェント用モデル (default: "inherit")
  write_model (str): 並列執筆エージェント用モデル (default: "flash")
  rewrite_model (str): 機械違反リライト用モデル (default: "flash")
  enable_semantic_audit (bool): 後半帯の意味ベース監査＆魂リライトを行うか (default: True)
  semantic_model (str): 意味監査の抽出用モデル (default: "flash")
  semantic_rewrite_model (str): 意味監査で拾われた行のリライト用モデル (default: "inherit")
  model (str): 上記モデルを一括上書きしたい場合のみ指定
  max_rewrite_rounds (int): 自動監査→リライト差し戻しの最大回数 (default: 2)
  write_back (bool): True でバックアップ後に ERB/CHAR へ反映、False で staging へ出力 (default: False)
  root (str): era-angal ルートパス (省略時は WORKSPACES[0] または既定パス)
"""

import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

DEFAULT_ROOT = Path(r"C:\Users\guile\era-angal")

BATCH_DEFINITIONS: dict[str, dict[str, Any]] = {
    "1": {"label": "Batch 1 (GO + MOVE)", "funcs": {"GO", "MOVE"}},
    "2": {"label": "Batch 2 (RETURN)", "funcs": {"RETURN"}},
    "3": {"label": "Batch 3 (COM 300-301)", "funcs": {"COM"}, "coms": {300, 301}},
    "4": {"label": "Batch 4 (COM 302-304)", "funcs": {"COM"}, "coms": {302, 303, 304}},
    "5": {
        "label": "Batch 5 (COM 309,311,313,320,340-342,370,390,393,399)",
        "funcs": {"COM"},
        "coms": {309, 311, 313, 320, 340, 341, 342, 370, 390, 393, 399},
    },
    "6": {
        "label": "Batch 6 (COM 360,361,367,372,373,380)",
        "funcs": {"COM"},
        "coms": {360, 361, 367, 372, 373, 380},
    },
    "7": {"label": "Batch 7 (END + UFUFU_START)", "funcs": {"END", "UFUFU_START"}},
}

STRICT_JIKKYO: dict[str, str] = {
    "密室": r"密室",
    "個室(説明)": r"個室(?:で|だ|だから|に|の|を)",
    "暗がり(説明)": r"暗がり(?:で|だ|だから|に|の)",
    "二人きりの部屋": r"二人きりの(?:部屋|空間|食卓)",
    "公衆の面前/人目のある場所": r"公衆の面前|人目のある(?:場所|外出先|ところ)",
    "デート実況": r"デート(?:中|の途中|先で|の延長|の続き|の流れ)",
    "脱がす/脱がされ": r"脱が(?:す|せ|さ)",
    "押し倒す/押し倒され": r"押し倒(?:す|せ|さ|し)",
    "奉仕": r"奉仕",
    "愛撫": r"愛撫",
    "振動": r"振動",
    "口で(責/奉/咥/使)": r"口で(?:責め|奉仕|咥え|使)",
    "背徳感/スリル": r"背徳感|スリル",
    "延長戦/帰還/まったり/スキンシップ": r"延長戦|帰還|(?<!止)まったり|スキンシップ",
}

SEC23_PATTERNS: dict[str, str] = {
    "ながら実況(ながら〜して/する)": r"ながら.{0,12}(?:して|する)",
    "行為要約(〜なんて)": r"(?:する|される|してくる|緩める|外す|かける|つける|包まれる)なんて",
    "場所セットアップ(こんな/この〜で)": r"(?:こんな|この)(?:場所|ところ|外|部屋|ベンチ|椅子|陰)で",
    "キャプション(この/こんな時間・瞬間)": r"(?:この|こんな)(?:時間|瞬間|ひととき)",
    "動作ト書き(自分の〜を/わたしの手で・ほうから)": r"自分の(?:お口|手|指|服|髪)を|わたしの(?:ほうから|手で)",
    "着衣物理・道具名(§12/§14)": r"服越し|布越し|下着越し|着衣のまま|ローター|バイブ",
    "場所理由・隠れ解説(外だからって/物陰/暗闇)": r"(?:外|お外|ここ|部屋|個室|物陰|角の陰)だからって|(?:角の|こっちの)物陰|暗闇(?:で|のなか|の中)",
}

SEMANTIC_TARGET_COMS = {340, 341, 342, 360, 361, 367, 370, 372, 373, 380, 393}

HEAD_INTERJECTION_RE = re.compile(
    r"^(?:あっ|あぁ|あう|ひゃ|ひぃ|んっ|んん|ん、|ふぁ|ふぅ|はぁ|きゃ|うっ|くっ|やっ|だめ|ちょっ)"
)

TAIL_STRIP_RE = re.compile(r"[！!？?♪☆…。、\s]+$")

ENDING_BUCKETS: dict[str, str] = {
    "ぞ系": r"ぞ$",
    "だぞ": r"だぞ$",
    "のだ/んだ": r"(?:のだ|んだ)$",
    "だよ/だね": r"(?:だよ|だね)$",
    "だよな/だな": r"(?:だよな|だな)$",
    "わよ/のよ": r"(?:わよ|のよ)$",
    "もん": r"もん$",
    "かな/かしら": r"(?:かな|かしら)$",
}

# §19: 境界付き原作照合候補（原作で 0〜1件しか出ない表現はそのキャラで禁止）
STYLE_CANDIDATE_PATTERNS: dict[str, str] = {
    "ちまう/じまう系(男言葉)": r"[ちじ]ま[うっいえお]",
    "〜くれよ(依頼・男言葉)": r"くれよ(?![う])",
    "命令形+よ(粗暴)": r"(?:しろ|やれ|見ろ|みろ|出せ|言え|来い|行け|止めろ|離せ|受け止めろ|待て|聞け|読め|食べろ|飲め|座れ|起きろ|寝ろ|脱げ|気をつけろ|おけ|寄れ|任せろ|触れ|掴め|抱け|吸え|舐め|動け|決めろ)よ(?:[っぉな～〜ー！!？?♪☆…。、\s]|$)",
    "禁止形+よ(粗暴)": r"(?:する|す|言う|言|見|触る|触れ|離す|逃げる|泣く|笑う|ごまかす|油断する|気にする|焦る|遠慮する|くじける|負ける|隠す)なよ",
    "〜だろうが(粗暴)": r"だろうが",
    "〜やがる(粗暴)": r"やが[るっりれ]",
    "〜だぜ/〜ぜ(文末)": r"(?:[だな]|る|く|す|つ|ぬ|ふ|む|ゆ|う|ぞ)ぜ(?:[！!？?♪☆…。、\s]|$)",
    "〜かよ(粗暴)": r"かよ(?:[！!？?♪☆…。、\s]|$)",
    "〜もんか": r"もんか",
    "〜じゃねえ/〜ねぇ(崩れ)": r"(?:じゃ|く|すげ|うめ|やべ|てめ)[ねねぇ]{1,2}(?:[！!？?♪☆…。、\s]|$)",
    "〜だべ/〜っしょ": r"(?:だべ|っしょ)(?:[！!？?♪☆…。、\s]|$)",
    "〜てやるっ": r"てやるっ",
    "〜ぞお": r"ぞお",
    "女言葉(わよ/のよ/だわ/かしら/ですわ)": r"(?:わよ|のよ|だわ|かしら|なのよ|ですわ|ますわ)(?:[！!？?♪☆…。、\s]|$)",
}


def compute_original_stats_and_context(files: dict[str, Any]) -> dict[str, Any]:
    """原作正本・関係性分析・設定ファイルからゼロコストで計量統計と生素材を抽出する。"""
    main_serif_lines: list[str] = []
    rel_summary = ""
    for sf in files.get("serif_files", []):
        if sf.name.endswith("_関係性分析.txt"):
            txt = sf.read_text(encoding="utf-8", errors="ignore")
            rel_summary = "\n".join(txt.splitlines()[:55])
        elif not sf.name.endswith("_転校生.txt") and not main_serif_lines:
            raw_lines = sf.read_text(encoding="utf-8", errors="ignore").splitlines()
            main_serif_lines = [l for l in raw_lines if l.strip().startswith("[")]

    n = len(main_serif_lines) or 1
    ending_rates: dict[str, float] = {}
    for label, pat in ENDING_BUCKETS.items():
        cnt = 0
        for l in main_serif_lines:
            body = TAIL_STRIP_RE.sub("", re.sub(r"^\[\d+\]\s*", "", l).strip().strip("「」"))
            if re.search(pat, body):
                cnt += 1
        ending_rates[label] = round(cnt / n * 100.0, 1)

    call_candidates = ["転校生くん", "おまえ", "お前", "あなた", "あんた", "きみ", "君"]
    call_rates: dict[str, float] = {}
    for w in call_candidates:
        cnt = sum(1 for l in main_serif_lines if w in l)
        if cnt > 0:
            call_rates[w] = round(cnt / n * 100.0, 1)

    # 均等間隔で生セリフを20本抜粋（長すぎない会話）
    samples: list[str] = []
    filtered = [
        re.sub(r"^\[\d+\]\s*", "", l).strip()
        for l in main_serif_lines
        if 12 <= len(l) <= 85
    ]
    if filtered:
        step = max(1, len(filtered) // 20)
        samples = [filtered[i] for i in range(0, len(filtered), step)][:20]

    # 設定ファイルの要点（最初の100行）
    setting_excerpt = ""
    for rf in files.get("record_files", []):
        if "設定" in rf.name:
            setting_excerpt = "\n".join(rf.read_text(encoding="utf-8", errors="ignore").splitlines()[:105])
            break

    # §19: 原作に 0〜1件しか出ない粗暴/崩れ/異性別語尾を自動特定
    orig_banned_style_pats: dict[str, str] = {}
    for label, pat in STYLE_CANDIDATE_PATTERNS.items():
        cnt = sum(1 for l in main_serif_lines if re.search(pat, l))
        if cnt <= 1:
            orig_banned_style_pats[label] = pat

    return {
        "orig_line_count": len(main_serif_lines),
        "ending_rates_pct": ending_rates,
        "call_rates_pct": call_rates,
        "original_samples": samples,
        "relations_top": rel_summary,
        "setting_excerpt": setting_excerpt,
        "orig_banned_style_pats": orig_banned_style_pats,
    }


class Slot:
    def __init__(
        self,
        slot_id: int,
        line_no: int,
        func_key: str,
        com_no: Optional[int],
        path_desc: str,
        notes: str,
        rand_group_id: Optional[int],
        rand_index: Optional[int],
        indent: str,
        current_text: str,
    ) -> None:
        self.slot_id = slot_id
        self.line_no = line_no
        self.func_key = func_key
        self.com_no = com_no
        self.path_desc = path_desc
        self.notes = notes
        self.rand_group_id = rand_group_id
        self.rand_index = rand_index
        self.indent = indent
        self.current_text = current_text


def resolve_root(explicit_root: str | None = None) -> Path:
    if explicit_root:
        return Path(explicit_root)
    ws = globals().get("WORKSPACES", ())
    if ws:
        return Path(ws[0])
    return DEFAULT_ROOT


def find_char_files(root: Path, char_no: int) -> dict[str, Any]:
    nn = f"{char_no:02d}"
    char_dir = root / "ERB" / "CHAR"
    date_matches = sorted(char_dir.glob(f"CHAR_{nn}_*_デート新設.ERB"))
    if not date_matches:
        raise FileNotFoundError(f"CHAR_{nn}_*_デート新設.ERB が見つかりません: {char_dir}")
    date_erb = date_matches[0]
    m = re.match(rf"CHAR_{nn}_(.+?)_デート新設\.ERB", date_erb.name)
    full_name = m.group(1) if m else ""

    # 名前の後ろ部分（苗字＋名前から下の名前候補を作る）
    asset_dir = root / "【重要】原作設定資料・アセット" / "03_原作キャラクター設定・口調照合資料"
    serif_dir = asset_dir / "原作セリフ抽出"
    record_dir = asset_dir / "キャラ設定・整合記録"

    serif_files = []
    if serif_dir.exists() and full_name:
        for p in sorted(serif_dir.glob("*.txt")):
            stem = p.stem.split("_")[0]
            if stem and (full_name.endswith(stem) or stem in full_name) and "・" not in p.stem:
                serif_files.append(p)

    record_files = sorted(record_dir.glob(f"CHAR_{nn}_*.txt")) if record_dir.exists() else []
    csv_files = sorted((root / "CSV").glob(f"Chara{nn}_*.csv"))
    if not csv_files:
        csv_files = sorted((root / "CSV").glob(f"Chara{char_no}_*.csv"))

    existing_erbs = sorted(
        p for p in char_dir.glob(f"CHAR_{nn}_*.ERB") if p != date_erb
    )

    return {
        "char_no": char_no,
        "nn": nn,
        "full_name": full_name,
        "date_erb": date_erb,
        "csv_files": csv_files,
        "serif_files": serif_files,
        "record_files": record_files,
        "existing_erbs": existing_erbs,
    }


def parse_erb_slots(lines: list[str]) -> tuple[list[Slot], dict[str, dict[str, Any]]]:
    """ERB を行単位で構文解析し、全 PRINTFORMW スロットと各関数メタ情報を返す。"""
    slots: list[Slot] = []
    funcs_meta: dict[str, dict[str, Any]] = {}
    stack: list[list[Any]] = []
    cur_func_name = ""
    cur_func_key = ""
    pending_notes: list[str] = []
    rand_group_counter = 0
    active_rand: dict[str, Any] | None = None
    seen_body_stmt = False

    for idx, raw in enumerate(lines, 1):
        s = raw.strip()
        if s.startswith("@KOJO_DATE_"):
            cur_func_name = s.split(",")[0].strip()
            if "_GO_" in cur_func_name:
                cur_func_key = "GO"
            elif "_RETURN_" in cur_func_name:
                cur_func_key = "RETURN"
            elif "_MOVE_" in cur_func_name:
                cur_func_key = "MOVE"
            elif "_COM_" in cur_func_name:
                cur_func_key = "COM"
            elif "_END_" in cur_func_name:
                cur_func_key = "END"
            elif "_UFUFU_START_" in cur_func_name:
                cur_func_key = "UFUFU_START"
            else:
                cur_func_key = "NEWSET"
            funcs_meta[cur_func_key] = {
                "header_line": idx,
                "name": cur_func_name,
                "return0_line": None,
                "slot_ids": [],
            }
            stack = []
            pending_notes = []
            active_rand = None
            seen_body_stmt = False
            continue

        if not cur_func_key:
            continue

        # 先頭 RETURN 0 検出（関数先頭、本体文が始まる前のみ）
        if (
            not seen_body_stmt
            and funcs_meta[cur_func_key]["return0_line"] is None
            and not stack
            and s.startswith("RETURN 0")
            and not s.startswith(";")
        ):
            funcs_meta[cur_func_key]["return0_line"] = idx
            continue

        # 注釈の蓄積
        if s.startswith(";"):
            if any(mark in s for mark in ("▼", "◆", "---")):
                pending_notes.append(s.lstrip("; ").strip())
                if len(pending_notes) > 4:
                    pending_notes = pending_notes[-4:]
            continue

        code = raw.split(";", 1)[0].strip()
        comment = raw.split(";", 1)[1].strip() if ";" in raw else ""
        if code:
            seen_body_stmt = True

        if re.match(r"^SELECTCASE\b", code):
            stack.append(["SELECT", code, "", idx, list(pending_notes)])
            pending_notes = []
            continue
        if re.match(r"^CASE\b|^CASEELSE\b", code):
            label = f"{code}" + (f" ({comment})" if comment else "")
            for it in reversed(stack):
                if it[0] == "SELECT":
                    it[2] = label
                    break
            pending_notes = []
            continue
        if re.match(r"^ENDSELECT\b", code):
            while stack and stack[-1][0] != "SELECT":
                stack.pop()
            if stack:
                stack.pop()
            pending_notes = []
            continue

        if re.match(r"^IF\b", code):
            label = f"{code}" + (f" ({comment})" if comment else "")
            stack.append(["IF", code, label, idx, list(pending_notes)])
            pending_notes = []
            continue
        if re.match(r"^ELSEIF\b|^ELSE\b", code):
            label = f"{code}" + (f" ({comment})" if comment else "")
            for it in reversed(stack):
                if it[0] == "IF":
                    it[2] = label
                    break
            continue
        if re.match(r"^ENDIF\b", code):
            while stack and stack[-1][0] != "IF":
                stack.pop()
            if stack:
                stack.pop()
            if active_rand and len(stack) < active_rand["depth"]:
                active_rand = None
            continue

        if re.match(r"^A\s*=\s*RAND:3\b", code):
            rand_group_counter += 1
            active_rand = {"id": rand_group_counter, "idx": 0, "depth": len(stack)}
            continue

        m_print = re.match(r"^(\s*)PRINTFORMW\s+「(.*)」\s*$", raw)
        if m_print and cur_func_key != "NEWSET":
            indent, inner = m_print.group(1), m_print.group(2)
            # COM番号抽出
            com_no = None
            if cur_func_key == "COM":
                for it in stack:
                    if it[0] == "SELECT" and it[1] == "SELECTCASE ARG:1":
                        mc = re.match(r"CASE\s+(\d+)", it[2])
                        if mc:
                            com_no = int(mc.group(1))
                        break

            # コンテキスト文字化
            path_parts = [it[2] for it in stack if not it[2].startswith(("IF A ==", "ELSEIF A ==", "ELSE"))]
            notes_parts = []
            for it in stack:
                notes_parts.extend(it[4])
            notes_parts.extend(pending_notes)
            # 直近ユニーク注釈を保持
            seen_n = set()
            uniq_notes = []
            for n in notes_parts:
                if n not in seen_n:
                    seen_n.add(n)
                    uniq_notes.append(n)

            rg_id = active_rand["id"] if active_rand else None
            rg_idx = active_rand["idx"] if active_rand else None
            if active_rand:
                active_rand["idx"] += 1

            sid = len(slots) + 1
            slots.append(
                Slot(
                    slot_id=sid,
                    line_no=idx,
                    func_key=cur_func_key,
                    com_no=com_no,
                    path_desc=" | ".join(path_parts),
                    notes=" / ".join(uniq_notes[-4:]),
                    rand_group_id=rg_id,
                    rand_index=rg_idx,
                    indent=indent,
                    current_text=inner,
                )
            )
            funcs_meta[cur_func_key]["slot_ids"].append(sid)

    return slots, funcs_meta


def filter_slots_by_batches(slots: list[Slot], batch_keys: list[str]) -> list[Slot]:
    selected: list[Slot] = []
    for s in slots:
        for bk in batch_keys:
            bdef = BATCH_DEFINITIONS[bk]
            if s.func_key not in bdef["funcs"]:
                continue
            if "coms" in bdef and s.com_no not in bdef["coms"]:
                continue
            selected.append(s)
            break
    return selected


def normalize_cp932_text(text: str) -> str:
    s = (
        text.strip()
        .replace("\u301c", "\uff5e")  # 〜 -> ～
        .replace("\u2014", "\u2015")  # — -> ―
        .replace("\u2212", "\uff0d")  # − -> －
        .replace("\u2665", "\u2661")  # ♥ -> ♡
        .replace("~", "～")
    )
    if s.startswith("「") and s.endswith("」") and len(s) >= 2:
        s = s[1:-1].strip()
    return s


def sanitize_ban_words(raw_list: list[str] | None) -> list[str]:
    """Prepエージェントがスラッシュや注釈付きで返しても個別NG語彙へ正規化する。"""
    cleaned: list[str] = []
    seen: set[str] = set()
    for item in raw_list or []:
        # 括弧注釈を除去し、区切り文字で分割
        no_paren = re.sub(r"[（(][^）)]*[）)]", "", str(item))
        for part in re.split(r"[/／、,・\s]+", no_paren):
            w = part.strip("「」『』\"' ")
            # 1文字や説明文（12文字超）は誤爆・無効防止のため除外
            if 2 <= len(w) <= 12 and w not in seen:
                seen.add(w)
                cleaned.append(w)
    return cleaned


def audit_slots(
    slots: list[Slot],
    target_slot_ids: set[int],
    existing_lines_set: set[str],
    char_ban_words: list[str] | None = None,
    orig_stats: dict[str, Any] | None = None,
    player_call_words: list[str] | None = None,
) -> dict[str, Any]:
    """全スロット＋対象バッチに対する機械監査を実行する。"""
    issues: dict[int, list[str]] = {}
    ban_words = [w for w in (char_ban_words or []) if w]
    call_words = [w for w in (player_call_words or ["転校生くん", "おまえ", "転校生"]) if w]

    def add_issue(sid: int, msg: str) -> None:
        issues.setdefault(sid, []).append(msg)

    # 重複カウント（全体）
    text_counts = Counter(s.current_text for s in slots if s.current_text)

    # RAND:3 グループ化
    rand_groups: dict[int, list[Slot]] = {}
    for s in slots:
        if s.rand_group_id is not None:
            rand_groups.setdefault(s.rand_group_id, []).append(s)

    for s in slots:
        if s.slot_id not in target_slot_ids:
            continue
        t = s.current_text
        if not t:
            add_issue(s.slot_id, "空台詞です")
            continue
        if t != t.strip():
            add_issue(s.slot_id, "先頭または末尾に不要な空白があります")
        try:
            if t.encode("cp932").decode("cp932") != t:
                add_issue(s.slot_id, "CP932往復一致に失敗する文字が含まれています")
        except UnicodeEncodeError as e:
            add_issue(s.slot_id, f"CP932非対応文字があります: {e}")

        for sym in ("~", "—", "♥", "(", ")", "（", "）", "%CALLNAME%"):
            if sym in t:
                add_issue(s.slot_id, f"禁止記号/裸CALLNAMEを含みます: {sym}")

        for label, pat in STRICT_JIKKYO.items():
            if re.search(pat, t):
                add_issue(s.slot_id, f"STRICT_JIKKYO違反 [{label}]")

        for label, pat in SEC23_PATTERNS.items():
            if re.search(pat, t):
                add_issue(s.slot_id, f"§23/§14禁止表現 [{label}]")

        for bw in ban_words:
            if bw in t:
                add_issue(s.slot_id, f"キャラ固有NG語彙 [{bw}]")

        for lbl, pat in ((orig_stats or {}).get("orig_banned_style_pats") or {}).items():
            if re.search(pat, t):
                add_issue(s.slot_id, f"§19原作未出現語尾・崩れ表現 [{lbl}]")

        if text_counts[t] > 1:
            add_issue(s.slot_id, "同一ファイル内で完全重複しています")
        if t in existing_lines_set:
            add_issue(s.slot_id, "同一キャラの既存ERB口上と完全重複しています")

    # RAND:3 多様性チェック（冒頭・末尾語尾被り・呼びかけ連打を検知）
    def ending_signature(txt: str) -> str:
        core = TAIL_STRIP_RE.sub("", txt)
        return core[-2:] if len(core) >= 2 else core

    for rg_id, grp in rand_groups.items():
        if not any(s.slot_id in target_slot_ids for s in grp):
            continue
        non_empty = [s for s in grp if s.current_text]
        if len(non_empty) == 3:
            heads = [s.current_text[:2] for s in non_empty]
            if len(set(heads)) < 3:
                seen = set()
                for s in non_empty:
                    h2 = s.current_text[:2]
                    if h2 in seen:
                        add_issue(s.slot_id, f"RAND:3 冒頭2文字重複 ('{h2}')")
                    seen.add(h2)
            n_starts = [s for s in non_empty if s.current_text.startswith("ん")]
            if len(n_starts) >= 2:
                for s in n_starts[1:]:
                    add_issue(s.slot_id, "RAND:3 内で「ん」始まりが2件以上あります")

            # 末尾2字（記号除く）の全一致・または3枠全て同一終助詞（例：〜ぞ/〜わ/〜よ）の連打を防止
            end2s = [ending_signature(s.current_text) for s in non_empty]
            if len(set(end2s)) < 3:
                seen_e: set[str] = set()
                for s, e2 in zip(non_empty, end2s):
                    if e2 in seen_e and s.slot_id in target_slot_ids:
                        add_issue(s.slot_id, f"RAND:3 末尾2文字重複 ('{e2}') — 語尾を変えてください")
                    seen_e.add(e2)

            # 3枠すべてに主人公呼びかけが入るワンパターン連打を防止
            has_call = [s for s in non_empty if any(cw in s.current_text for cw in call_words)]
            if len(has_call) >= 3 and has_call[-1].slot_id in target_slot_ids:
                add_issue(has_call[-1].slot_id, "RAND:3 の3枠すべてに主人公呼びかけが連続しています（1枠は呼びかけ無しにしてください）")

    # 全体語尾偏り・呼びかけ偏りチェック（原作比率に対して極端な偏りがあれば超過分の一部をリライト対象へ）
    target_slots = [s for s in slots if s.slot_id in target_slot_ids and s.current_text]
    if target_slots and len(target_slots) >= 30:
        orig_endings = (orig_stats or {}).get("ending_rates_pct", {})
        for lbl, pat in (("ぞ系", r"ぞ$"),):
            hits = [s for s in target_slots if re.search(pat, TAIL_STRIP_RE.sub("", s.current_text))]
            rate = len(hits) / len(target_slots) * 100.0
            limit = max(12.0, min(20.0, float(orig_endings.get(lbl, 6.0)) * 2.0))
            if rate > limit:
                excess = int(len(hits) - len(target_slots) * (limit / 100.0))
                for s in hits[-max(1, excess):]:
                    add_issue(s.slot_id, f"語尾'{lbl}'が過剰偏重({rate:.1f}% > 上限{limit:.0f}%)のため別語尾へ変更")

        call_hits = [s for s in target_slots if any(cw in s.current_text for cw in call_words)]
        call_rate = len(call_hits) / len(target_slots) * 100.0
        if call_rate > 38.0:
            excess_c = int(len(call_hits) - len(target_slots) * 0.35)
            for s in call_hits[-max(1, excess_c):]:
                add_issue(s.slot_id, f"主人公呼びかけが過剰({call_rate:.1f}% > 38%)のため呼びかけ無し・別表現へ変更")

    target_texts = [s.current_text for s in target_slots]
    head_excl = sum(1 for t in target_texts if HEAD_INTERJECTION_RE.match(t))
    excl_rate = (head_excl / len(target_texts) * 100.0) if target_texts else 0.0

    return {
        "issues": issues,
        "checked_count": len(target_slot_ids),
        "ng_count": len(issues),
        "head_interjection_rate": round(excl_rate, 1),
    }


def build_lines_from_slots(
    orig_lines: list[str],
    slots: list[Slot],
    funcs_meta: dict[str, dict[str, Any]],
    unlock_complete_funcs: bool = True,
) -> list[str]:
    new_lines = list(orig_lines)
    for s in slots:
        new_lines[s.line_no - 1] = f"{s.indent}PRINTFORMW 「{s.current_text}」"

    if unlock_complete_funcs:
        # 各パートがすべて非空なら先頭 RETURN 0 をコメントアウト/削除
        completed_any = False
        slots_by_id = {s.slot_id: s for s in slots}
        for fk, meta in funcs_meta.items():
            if fk == "NEWSET":
                continue
            sids = meta["slot_ids"]
            if sids and all(slots_by_id[sid].current_text != "" for sid in sids):
                completed_any = True
                rline = meta["return0_line"]
                if rline is not None:
                    new_lines[rline - 1] = "; " + new_lines[rline - 1] + " ; ワークフローで全枠充足確認済"
        if completed_any and "NEWSET" in funcs_meta:
            rline = funcs_meta["NEWSET"]["return0_line"]
            if rline is not None:
                new_lines[rline - 1] = "; " + new_lines[rline - 1] + " ; ワークフローで入口解除"
    return new_lines


def verify_erb_syntax(lines: list[str]) -> list[str]:
    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    for i, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or s.startswith(";"):
            continue
        code = raw.split(";", 1)[0].strip()
        if re.match(r"^IF\b", code):
            stack.append(("IF", i))
        elif re.match(r"^ENDIF\b", code):
            if not stack or stack[-1][0] != "IF":
                errors.append(f"L{i}: ENDIF不一致")
            else:
                stack.pop()
        elif re.match(r"^SELECTCASE\b", code):
            stack.append(("SELECT", i))
        elif re.match(r"^ENDSELECT\b", code):
            if not stack or stack[-1][0] != "SELECT":
                errors.append(f"L{i}: ENDSELECT不一致")
            else:
                stack.pop()
    for kind, ln in stack:
        errors.append(f"L{ln}: 未閉じの {kind}")
    return errors


def chunk_slots_preserving_rand(slots: list[Slot], chunk_size: int) -> list[list[Slot]]:
    """RAND:3 グループを途中で分断しないよう調整してチャンク分割する。"""
    chunks: list[list[Slot]] = []
    cur: list[Slot] = []
    i = 0
    while i < len(slots):
        rg = slots[i].rand_group_id
        group = [slots[i]]
        j = i + 1
        while j < len(slots) and rg is not None and slots[j].rand_group_id == rg:
            group.append(slots[j])
            j += 1
        if cur and len(cur) + len(group) > chunk_size:
            chunks.append(cur)
            cur = []
        cur.extend(group)
        i = j
    if cur:
        chunks.append(cur)
    return chunks


# ============================================================
# run_workflow オーケストレーション本体
# ============================================================
async def run_kojo_workflow() -> dict[str, Any]:
    cfg = globals().get("args", {}) or {}
    if "char_no" not in cfg:
        raise ValueError("Args に 'char_no' (例: 68) を指定してください。")

    char_no = int(cfg["char_no"])
    mode = str(cfg.get("mode", "write"))  # "write" | "audit_rewrite"
    chunk_size = int(cfg.get("chunk_size", 180))
    heavy_chunk_size = int(cfg.get("heavy_chunk_size", 55))
    override_model = cfg.get("model")
    prep_model = str(override_model or cfg.get("prep_model", "inherit"))
    write_model = str(override_model or cfg.get("write_model", "flash"))
    rewrite_model = str(override_model or cfg.get("rewrite_model", "flash"))
    enable_semantic_audit = bool(cfg.get("enable_semantic_audit", True))
    semantic_model = str(override_model or cfg.get("semantic_model", "flash"))
    semantic_rewrite_model = str(override_model or cfg.get("semantic_rewrite_model", "inherit"))
    max_rounds = int(cfg.get("max_rewrite_rounds", 3))
    write_back = bool(cfg.get("write_back", False))
    batch_keys = [str(b) for b in cfg.get("batches", ["1", "2", "3", "4", "5", "6", "7"])]

    root = resolve_root(cfg.get("root"))
    claude_path = root / "CLAUDE.md"
    if not claude_path.exists():
        raise FileNotFoundError(f"CLAUDE.md が見つかりません: {claude_path}")
    claude_md_text = claude_path.read_text(encoding="utf-8")

    files = find_char_files(root, char_no)
    date_erb: Path = files["date_erb"]
    orig_bytes = date_erb.read_bytes()
    orig_lines = orig_bytes.decode("cp932").splitlines()
    slots, funcs_meta = parse_erb_slots(orig_lines)

    # 既存他ファイル台詞（重複防止用）
    existing_lines_set: set[str] = set()
    for ef in files["existing_erbs"]:
        for raw in ef.read_bytes().decode("cp932", errors="ignore").splitlines():
            m = re.match(r"^\s*PRINTFORMW\s+「(.*)」\s*$", raw)
            if m and m.group(1):
                existing_lines_set.add(m.group(1))

    phase("Phase 1: CLAUDE.md と原作正本・手引書の精読")
    prep_paths = {
        "claude_md": str(claude_path),
        "date_guide": str(root / "【重要】口上作成ルール・手引書" / "口上手引書_デート新設編.md"),
        "koujo_rules": str(root / "【重要】口上作成ルール・手引書" / "KOUJO_RULES_今回の学び.md"),
        "shiten_ledger": str(root / "【重要】口上作成ルール・手引書" / "口上視点発話者固定台帳_20260825.md"),
        "csv_files": [str(p) for p in files["csv_files"]],
        "serif_files": [str(p) for p in files["serif_files"]],
        "record_files": [str(p) for p in files["record_files"]],
        "existing_erbs": [str(p) for p in files["existing_erbs"]],
    }
    orig_stats = compute_original_stats_and_context(files)
    log(
        f"対象: {date_erb.name} / モード: {mode} / バッチ: {batch_keys} / "
        f"models=(prep:{prep_model}, write:{write_model}, rewrite:{rewrite_model})"
    )
    log(f"原作実測: 語尾={orig_stats['ending_rates_pct']}, 呼称={orig_stats['call_rates_pct']}")

    prep_prompt = f"""最初に以下の絶対原則（CLAUDE.md）を熟読し、絶対に遵守してください。

=== CLAUDE.md ===
{claude_md_text}
=================

【Pythonによる原作実測値（参考）】
{json.dumps({'ending_rates_pct': orig_stats['ending_rates_pct'], 'call_rates_pct': orig_stats['call_rates_pct']}, ensure_ascii=False)}

【あなたの任務（事前調査・キャラ魂固定台帳の作成）】
対象キャラクター: {files['nn']}_{files['full_name']}
必ず以下の資料を実際に read_file 等で確認してください（存在しないものはスキップし、あるものは必ず一次資料まで読むこと）：
{json.dumps(prep_paths, ensure_ascii=False, indent=2)}

確認すべきポイント：
1. 原作正本（serif_files）を基準とした一人称・二人称・主人公呼称（恋人時の特別呼称含む）・他キャラ特別呼称
2. 特徴語尾と文法用法・実際の分散（1つの語尾ばかり連発しないためのバリエーション一覧）
3. 原作に存在しないため絶対禁止すべき語彙・語尾・誇張表現（ban_words には注釈・スラッシュを含めず、1要素＝1語のみの純粋な文字列配列で列挙すること。例: ["わたくし", "ぼく", "おまえ"]）
4. 部活・趣味・口癖・固有モチーフ・共演上位キャラとの日常話題（デート中の会話に自然に織り込むネタリスト）
5. CSVの SAVESTR:6 / SAVESTR:7（固有デート先の有無）
6. 既存 CHAR_{files['nn']}_*.ERB の KOJO_JUN（告白本文）の要旨（CASE 399 重複回避用）
7. 性愛・嫌悪時の反応軸（§16・§17準拠）
"""
    profile_schema = {
        "type": "object",
        "properties": {
            "first_person": {"type": "string"},
            "second_person": {"type": "string"},
            "player_call": {"type": "string"},
            "special_calls": {"type": "array", "items": {"type": "string"}},
            "speech_style_summary": {"type": "string"},
            "ending_grammar_rules": {"type": "string"},
            "ending_variety_examples": {"type": "array", "items": {"type": "string"}},
            "laugh_and_habits": {"type": "string"},
            "favorite_topics_and_relations": {"type": "array", "items": {"type": "string"}},
            "sex_and_hate_axis": {"type": "string"},
            "unique_date_spots": {"type": "string"},
            "kojo_jun_confession_note": {"type": "string"},
            "ban_words": {"type": "array", "items": {"type": "string"}},
            "sample_original_lines": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "first_person",
            "second_person",
            "player_call",
            "speech_style_summary",
            "ending_grammar_rules",
            "ending_variety_examples",
            "laugh_and_habits",
            "favorite_topics_and_relations",
            "sex_and_hate_axis",
            "ban_words",
            "sample_original_lines",
        ],
    }
    char_profile = await agent(
        prep_prompt,
        schema=profile_schema,
        role=f"Prep {files['nn']} {files['full_name']}",
        model=prep_model,
    )
    ban_words = sanitize_ban_words(char_profile.get("ban_words", []))
    log(f"事前調査完了: 一人称={char_profile.get('first_person')}, NG語数={len(ban_words)} {ban_words[:10]}")

    # 執筆エージェントへ渡すキャラ参照パック（生セリフ＋設定要約＋関係性）
    writer_char_pack = {
        "profile": char_profile,
        "orig_ending_rates_pct": orig_stats["ending_rates_pct"],
        "orig_call_rates_pct": orig_stats["call_rates_pct"],
        "original_raw_samples": orig_stats["original_samples"],
        "relations_top": orig_stats["relations_top"],
        "setting_excerpt": orig_stats["setting_excerpt"],
        "orig_banned_style_labels": list(orig_stats.get("orig_banned_style_pats", {}).keys()),
    }

    # 対象スロット抽出
    selected_slots = filter_slots_by_batches(slots, batch_keys)
    target_slot_ids = {s.slot_id for s in selected_slots}
    slots_by_id = {s.slot_id: s for s in slots}

    staging_dir = root / "開発・監査ログ_作業スクリプト" / "workflow_staging"
    staging_dir.mkdir(parents=True, exist_ok=True)
    wip_path = staging_dir / f"{date_erb.stem}_wip.ERB"

    if mode == "write":
        write_schema = {
            "type": "object",
            "properties": {
                "items": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "slot_id": {"type": "integer"},
                            "text": {"type": "string"},
                        },
                        "required": ["slot_id", "text"],
                    },
                }
            },
            "required": ["items"],
        }

        def make_writer_prompt(batch_label: str, idx: int, total_chunks: int, chunk: list[Slot]) -> str:
            payload = [
                {
                    "slot_id": s.slot_id,
                    "func": s.func_key,
                    "com": s.com_no,
                    "context": s.path_desc,
                    "notes": s.notes,
                    "rand_group": s.rand_group_id,
                    "rand_idx": s.rand_index,
                }
                for s in chunk
            ]
            return f"""あなたは era-angal の熟練口上ライターです。まず以下の絶対原則（CLAUDE.md）に従ってください。

=== CLAUDE.md ===
{claude_md_text}
=================

【キャラ魂・原作実測データ（必ずここを手本にすること）】
{json.dumps(writer_char_pack, ensure_ascii=False)}

【重要：金太郎飴防止＆生きたキャラらしさの鉄則】
1. **同じ語尾・同じ呼びかけの連打禁止**：
   - 原作実測比率（orig_ending_rates_pct / orig_call_rates_pct）を必ず意識すること。
   - **呼びかけ（転校生くん・おまえ等）は全体の30%以下**に抑え、7割以上は呼びかけ無しで話し、同じ RAND:3 の3枠すべてに呼びかけを入れない。
   - 特定の特徴語尾（例：「〜ぞ」「だぞ」等）を乱発しない（12%以下目標）。体言止め・疑問・感嘆・誘いかけ・柔らかい文末（〜のだ/〜なぁ♪/〜だよな/〜しよう/〜かな）へ多彩に散らすこと。
2. **部活・趣味・関係者ネタを自然に織り込む**：
   - favorite_topics_and_relations や relations_top（共演上位の友人・後輩・部員・家族）や部活・趣味の話題を、デート先や会話の流れに合わせてチャンク内にバランスよく混ぜること。
3. **実況・状況解説・ト書きゼロ**：
   - 「密室で」「暗がりで」「脱がされるなんて」「後ろから」「〜しながら」「〜するこの時間」「わたしの手で」等を禁止。
   - 主客（家38=客/家39=主/COM373=奉仕/COM380=受け/UFUFU CASE0-2=受け/CASE3-4=攻め）と非合意（TALENT:152==0 / CASE2は絶対甘くしない）を厳守。
4. **RAND:3 多様性＆表記**：
   - 同じ rand_group の3枠は「冒頭2文字」「末尾2文字」「感情の切り口」をすべて変え、「ん」始まりは最大1件。
   - 未実行行動（料理名・曲名・勝敗・春以外の満開・泳いだ等）を断定しない。
   - text には外側の「」を含めず台詞本文のみ（~・—・♥・()・（）・裸%CALLNAME%禁止）。orig_banned_style_labels の語尾・乱暴表現は絶対禁止。一文一義で短く切り、句読点なしで25字以上繋ぐ一息の説明長文（「〜されたら〜じゃないか」「〜しただけなのに」等）や同じ表現の連発を避けること（「密着」「至近距離」等の単語自体は不自然な説明調でなければ使用可）。不明点は {root / 'ERB' / 'COMF'} や原作正本を read_file で確認可。

【担当 {batch_label} チャンク #{idx + 1}/{total_chunks}（{len(chunk)} 枠）】
以下の全 slot_id を漏れなく執筆し JSON で返してください：
{json.dumps(payload, ensure_ascii=False, separators=(',', ':'))}
"""

        for bk in batch_keys:
            b_slots = [s for s in filter_slots_by_batches(slots, [bk]) if not s.current_text]
            if not b_slots:
                log(f"{BATCH_DEFINITIONS[bk]['label']}: 未執筆枠なし（スキップ）")
                continue
            b_label = BATCH_DEFINITIONS[bk]["label"]
            cur_chunk_size = heavy_chunk_size if bk in ("5", "6", "7") else chunk_size
            chunks = chunk_slots_preserving_rand(b_slots, cur_chunk_size)
            phase(f"Phase 2-{bk}: {b_label} 並列執筆 ({len(b_slots)} 枠 / {len(chunks)} チャンク, size<={cur_chunk_size})")
            results = await parallel(
                list(enumerate(chunks)),
                lambda pair: agent(
                    make_writer_prompt(b_label, pair[0], len(chunks), pair[1]),
                    schema=write_schema,
                    role=f"B{bk} Chunk {pair[0] + 1}/{len(chunks)}",
                    model=write_model,
                ),
            )
            for res in results:
                for item in res.get("items", []):
                    sid = int(item["slot_id"])
                    if sid in slots_by_id:
                        slots_by_id[sid].current_text = normalize_cp932_text(str(item["text"]))

            # バッチ完了ごとにステージングへ中間保存
            wip_lines = build_lines_from_slots(orig_lines, slots, funcs_meta, unlock_complete_funcs=False)
            wip_bytes = ("\r\n".join(wip_lines) + "\r\n").encode("cp932", errors="replace")
            wip_path.write_bytes(wip_bytes)
            log(f"{b_label} 完了 -> 中間保存: {wip_path.name}")

    # Phase 3: 自動監査 + 並列リライトループ
    phase("Phase 3: 自動監査ゲート & NG行の並列リライト")
    player_call_words = [
        k for k in orig_stats.get("call_rates_pct", {}).keys() if len(k) >= 2
    ] or ["転校生くん", "おまえ"]
    audit_res = audit_slots(slots, target_slot_ids, existing_lines_set, ban_words, orig_stats, player_call_words)
    log(
        f"初回監査: checked={audit_res['checked_count']}, ng={audit_res['ng_count']}, "
        f"冠頭感嘆符率={audit_res['head_interjection_rate']}%"
    )

    rewrite_schema = {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "slot_id": {"type": "integer"},
                        "text": {"type": "string"},
                    },
                    "required": ["slot_id", "text"],
                },
            }
        },
        "required": ["items"],
    }

    rand_siblings: dict[int, list[Slot]] = {}
    for s in slots:
        if s.rand_group_id is not None:
            rand_siblings.setdefault(s.rand_group_id, []).append(s)

    for rnd in range(1, max_rounds + 1):
        ng_map: dict[int, list[str]] = audit_res["issues"]
        if not ng_map:
            break
        log(f"リライト Round {rnd}: {len(ng_map)} 枠を差し戻し中...")

        ng_sids = sorted(ng_map.keys())
        ng_chunks = [ng_sids[i : i + 40] for i in range(0, len(ng_sids), 40)]

        def make_rewrite_prompt(idx: int, sid_list: list[int]) -> str:
            payload = []
            for sid in sid_list:
                s = slots_by_id[sid]
                sibs = [
                    {"slot_id": x.slot_id, "text": x.current_text}
                    for x in rand_siblings.get(s.rand_group_id or -1, [])
                    if x.slot_id != sid
                ]
                payload.append(
                    {
                        "slot_id": sid,
                        "context": s.path_desc,
                        "notes": s.notes,
                        "current_text": s.current_text,
                        "violations": ng_map[sid],
                        "rand_siblings": sibs,
                    }
                )
            return f"""あなたは era-angal の厳格な口上校正・リライト担当です。まず CLAUDE.md の絶対原則に従ってください。

=== CLAUDE.md ===
{claude_md_text}
=================

【キャラクター魂台帳】
{json.dumps(char_profile, ensure_ascii=False, indent=2)}

【任務】
以下の各スロットで監査違反（violations）が検出されました。
特に「§19原作未出現語尾・崩れ表現」（ちまう/じまう/くれよ/命令+よ/禁止+よ/だろうが/やがる等）が指摘されている場合は、原作の正本にある自然な言い回し（例：「〜てしまう/ちゃう」「〜してくれ/〜してくれないか」「〜しろ！/〜してくれ」「〜するな」等）へキャラ口調を崩さず書き直してください。
違反理由を完全に解消し、かつ rand_siblings（同じ RAND:3 の兄弟行）と冒頭2文字・「ん」始まり・重複が一切被らない生きた台詞へ書き直してください。
（外側の「」は含めないこと）

{json.dumps(payload, ensure_ascii=False, indent=2)}
"""

        rw_results = await parallel(
            list(enumerate(ng_chunks)),
            lambda pair: agent(
                make_rewrite_prompt(pair[0], pair[1]),
                schema=rewrite_schema,
                role=f"Rewrite R{rnd}-{pair[0] + 1}",
                model=rewrite_model,
            ),
        )
        for res in rw_results:
            for item in res.get("items", []):
                sid = int(item["slot_id"])
                if sid in slots_by_id:
                    slots_by_id[sid].current_text = normalize_cp932_text(str(item["text"]))

        audit_res = audit_slots(slots, target_slot_ids, existing_lines_set, ban_words, orig_stats, player_call_words)
        log(
            f"Round {rnd} 再監査: ng={audit_res['ng_count']}, "
            f"冠頭感嘆符率={audit_res['head_interjection_rate']}%"
        )

    # Phase 3.5: 後半・濃厚パートの意味ベース監査 & キャラ魂リライト
    if enable_semantic_audit:
        sem_slots = [
            s for s in selected_slots
            if s.current_text and (s.func_key in ("UFUFU_START", "END") or s.com_no in SEMANTIC_TARGET_COMS)
        ]
        if sem_slots:
            phase(f"Phase 3.5: 後半パート意味監査 ({len(sem_slots)} 枠) -> 魂注入リライト")
            sem_chunks = [sem_slots[i : i + 80] for i in range(0, len(sem_slots), 80)]
            sem_audit_schema = {
                "type": "object",
                "properties": {
                    "flagged": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "slot_id": {"type": "integer"},
                                "reason": {"type": "string"},
                                "fix_hint": {"type": "string"},
                            },
                            "required": ["slot_id", "reason", "fix_hint"],
                        },
                    }
                },
                "required": ["flagged"],
            }

            def make_sem_audit_prompt(idx: int, chunk: list[Slot]) -> str:
                items = [
                    {"slot_id": s.slot_id, "func": s.func_key, "com": s.com_no, "ctx": s.path_desc, "text": s.current_text}
                    for s in chunk
                ]
                return f"""あなたは era-angal の鬼の品質監査官です。CLAUDE.md とキャラ設定を基準に、以下の後半パート台詞を厳しく査定してください。

【キャラ魂・性愛軸】
{json.dumps({'first_person': char_profile.get('first_person'), 'sex_and_hate_axis': char_profile.get('sex_and_hate_axis'), 'speech_style_summary': char_profile.get('speech_style_summary'), 'favorite_topics_and_relations': char_profile.get('favorite_topics_and_relations'), 'setting_excerpt': orig_stats['setting_excerpt']}, ensure_ascii=False)}

【摘発すべき2大不良パターン（これに該当する slot_id のみ flagged に挙げる）】
1. **隠れ状況解説・場所理由の前置き**
   - 禁止ワードを避けたつもりで「外だからって〜」「隣の席で〜」「この角の陰なら」「物陰で」「暗闇で」「誰かに見られる前に〜」等と、分岐ラベル（屋外／映画館／密室／家）を言い換えて説明・言い訳する枕詞がついている台詞。
   - 動作・体勢の解説（「後ろから〜」「声を押し殺しながら」等）も摘発対象。
2. **キャラ喪失・汎用エロ/恋愛テンプレ化**
   - 別のキャラの名前と語尾に変えてもそのまま成立してしまう無個性な台詞。
   - このキャラ固有の芯（例：無自覚セクシー・勘違い応援ノリ・不器用・プライド・取引癖・固有の語彙など）が抜け落ちて、「恥ずかしい／我慢できない／誰か来たらどうするの」等の一般テンプレートに逃げている台詞。
   （※ただし合意なし拒否 `TALENT:152==0` / `CASE 2` がキャラ本来の裏切り・傷つきとして書けている行は残してよい）

【査定対象 #{idx + 1}/{len(sem_chunks)}（{len(chunk)} 枠）】
問題のある枠だけ flagged に出力してください（問題なければ空配列）。
{json.dumps(items, ensure_ascii=False, separators=(',', ':'))}
"""

            sem_results = await parallel(
                list(enumerate(sem_chunks)),
                lambda pair: agent(
                    make_sem_audit_prompt(pair[0], pair[1]),
                    schema=sem_audit_schema,
                    role=f"SemanticAudit {pair[0] + 1}/{len(sem_chunks)}",
                    model=semantic_model,
                ),
            )
            flagged_map: dict[int, dict[str, str]] = {}
            for res in sem_results:
                for it in res.get("flagged", []):
                    sid = int(it["slot_id"])
                    if sid in slots_by_id:
                        flagged_map[sid] = {"reason": it["reason"], "fix_hint": it["fix_hint"]}

            log(f"意味監査結果: {len(flagged_map)} / {len(sem_slots)} 枠をリライト対象として抽出")

            if flagged_map:
                f_sids = sorted(flagged_map.keys())
                f_chunks = [f_sids[i : i + 35] for i in range(0, len(f_sids), 35)]

                def make_sem_rw_prompt(idx: int, sid_list: list[int]) -> str:
                    payload = []
                    for sid in sid_list:
                        s = slots_by_id[sid]
                        sibs = [
                            {"slot_id": x.slot_id, "text": x.current_text}
                            for x in rand_siblings.get(s.rand_group_id or -1, [])
                            if x.slot_id != sid
                        ]
                        payload.append(
                            {
                                "slot_id": sid,
                                "context": s.path_desc,
                                "notes": s.notes,
                                "current_text": s.current_text,
                                "reason": flagged_map[sid]["reason"],
                                "fix_hint": flagged_map[sid]["fix_hint"],
                                "rand_siblings": sibs,
                            }
                        )
                    return f"""あなたは era-angal のトップ口上ライターです。CLAUDE.md を絶対厳守し、後半パートでも「生きているそのキャラクター本人」の肉声へ全面リライトしてください。

=== CLAUDE.md ===
{claude_md_text}
=================

【キャラ魂・性愛の核・原作生台詞】
{json.dumps(writer_char_pack, ensure_ascii=False)}

【リライト絶対方針（汎用テンプレ＆環境ラベル解説の完全撤廃）】
1. **場所や環境（外／映画／家／密室）を理由にした前置きを一切書かない。**
   - 「外だからって」「隣の席で」「物陰なら」「誰かに見られたら」といった説明的な枕詞を削ぎ落とし、**触れた瞬間の温度・呼吸・勘違い・相手への直接の呼びかけ／要求／戸惑い**から書き出すこと。
2. **このキャラならではの「性愛の芯」と「固有語彙・ノリ」を濃く出す。**
   - どのキャラが言っても同じ台詞はNG。このキャラの性格・部活・クセ・心の揺れ（sex_and_hate_axis 参照）が1行読んだだけで伝わる台詞にすること。
3. **RAND:3（rand_siblings）と冒頭2字・末尾2字・「ん」始まり・呼びかけ連打が被らないようにする。**
4. **外側の「」は含めず本文のみ（~・—・♥・()・（）・裸%CALLNAME%禁止）。**

【リライト担当 #{idx + 1}/{len(f_chunks)}（{len(sid_list)} 枠）】
{json.dumps(payload, ensure_ascii=False, separators=(',', ':'))}
"""

                srw_results = await parallel(
                    list(enumerate(f_chunks)),
                    lambda pair: agent(
                        make_sem_rw_prompt(pair[0], pair[1]),
                        schema=rewrite_schema,
                        role=f"SoulRewrite {pair[0] + 1}/{len(f_chunks)}",
                        model=semantic_rewrite_model,
                    ),
                )
                for res in srw_results:
                    for item in res.get("items", []):
                        sid = int(item["slot_id"])
                        if sid in slots_by_id:
                            slots_by_id[sid].current_text = normalize_cp932_text(str(item["text"]))

                # 魂リライト後の最終機械監査＆再修正（1ラウンド）
                audit_res = audit_slots(slots, target_slot_ids, existing_lines_set, ban_words, orig_stats, player_call_words)
                log(f"魂リライト後の機械監査: ng={audit_res['ng_count']}")
                if audit_res["issues"]:
                    ng_map2 = audit_res["issues"]
                    ng_chunks2 = [sorted(ng_map2.keys())[i : i + 40] for i in range(0, len(ng_map2), 40)]

                    def make_post_rw_prompt(sid_list: list[int]) -> str:
                        pl = [
                            {
                                "slot_id": sid,
                                "context": slots_by_id[sid].path_desc,
                                "current_text": slots_by_id[sid].current_text,
                                "violations": ng_map2[sid],
                                "rand_siblings": [
                                    {"slot_id": x.slot_id, "text": x.current_text}
                                    for x in rand_siblings.get(slots_by_id[sid].rand_group_id or -1, [])
                                    if x.slot_id != sid
                                ],
                            }
                            for sid in sid_list
                        ]
                        return f"以下の監査違反を完全に解消し、キャラ口調（一人称={char_profile.get('first_person')}）を保って書き直してください。外側の「」は不要。\n{json.dumps(pl, ensure_ascii=False, separators=(',', ':'))}"

                    post_res = await parallel(
                        ng_chunks2,
                        lambda sids: agent(
                            make_post_rw_prompt(sids),
                            schema=rewrite_schema,
                            role="PostAuditFix",
                            model=rewrite_model,
                        ),
                    )
                    for res in post_res:
                        for item in res.get("items", []):
                            sid = int(item["slot_id"])
                            if sid in slots_by_id:
                                slots_by_id[sid].current_text = normalize_cp932_text(str(item["text"]))
                    audit_res = audit_slots(slots, target_slot_ids, existing_lines_set, ban_words, orig_stats, player_call_words)
                    log(f"最終機械監査: ng={audit_res['ng_count']}")

    phase("Phase 4: 構文検証 & CP932/CRLF 安全保存")
    final_lines = build_lines_from_slots(orig_lines, slots, funcs_meta, unlock_complete_funcs=True)
    syn_errors = verify_erb_syntax(final_lines)
    if syn_errors:
        raise RuntimeError(f"ERB 構文整合エラーを検出したため保存を中止しました: {syn_errors[:10]}")

    out_text = "\r\n".join(final_lines) + "\r\n"
    out_bytes = out_text.encode("cp932")
    if out_bytes.decode("cp932") != out_text:
        raise RuntimeError("CP932 ラウンドトリップ検証に失敗しました。")
    if out_bytes.count(b"\n") != out_bytes.count(b"\r\n"):
        raise RuntimeError("単独 LF を検出しました。")

    if write_back:
        backup_dir = root / "開発・監査ログ_作業スクリプト" / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = backup_dir / f"{date_erb.stem}_{ts}.ERB.bak"
        backup_path.write_bytes(orig_bytes)
        date_erb.write_bytes(out_bytes)
        saved_path = date_erb
        log(f"バックアップ保存: {backup_path}")
        log(f"本校へ反映完了: {saved_path} ({len(out_bytes):,} bytes)")
    else:
        staging_dir = root / "開発・監査ログ_作業スクリプト" / "workflow_staging"
        staging_dir.mkdir(parents=True, exist_ok=True)
        saved_path = staging_dir / date_erb.name
        saved_path.write_bytes(out_bytes)
        log(f"ステージングへ出力完了（write_back=False）: {saved_path} ({len(out_bytes):,} bytes)")

    return {
        "char_no": char_no,
        "char_name": files["full_name"],
        "mode": mode,
        "batches": batch_keys,
        "saved_path": str(saved_path),
        "bytes": len(out_bytes),
        "remaining_ng": audit_res["ng_count"],
        "remaining_issues_sample": {str(k): v for k, v in list(audit_res["issues"].items())[:10]},
        "head_interjection_rate": audit_res["head_interjection_rate"],
    }


result = await run_kojo_workflow()
log("完了サマリー:", json.dumps(result, ensure_ascii=False))

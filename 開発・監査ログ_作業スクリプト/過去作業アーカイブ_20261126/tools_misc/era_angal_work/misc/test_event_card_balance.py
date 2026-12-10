from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
EVENT = ROOT / "ERB/EVENT_BOARD_イベントボード周回.ERB"
GACHA = ROOT / "ERB/GACHA_ガチャシステム.ERB"
DECK = ROOT / "ERB/DECK_BATTLE_校内定期戦.ERB"
NORMALIZED_CARD_TOTAL = "LOCAL:4 = CFLAG:Z:303 + CFLAG:Z:304 + CFLAG:Z:305 + CFLAG:Z:306 / 2"


def read(path: Path) -> str:
    return path.read_bytes().decode("cp932").replace("\r\n", "\n")


class EventCardBalanceTests(unittest.TestCase):
    def test_event_score_uses_normalized_fourth_stat(self):
        text = read(EVENT)
        self.assertEqual(text.count(f"\t{NORMALIZED_CARD_TOTAL}\n"), 2)

    def test_shared_recalc_and_school_deck_remain_unchanged(self):
        self.assertIn("CFLAG:(LOCAL:75):306 *= 2", read(GACHA))
        deck = read(DECK)
        self.assertIn("LOCAL:1 += CFLAG:ARG:306 * 2", deck)
        self.assertIn("LOCAL:1 = DECK_MEMBER_SCORE(Z)", deck)
        self.assertIn(
            "LOCAL:7 = (CFLAG:Z:303 + CFLAG:Z:304 + CFLAG:Z:305 + CFLAG:Z:306) * 2",
            deck,
        )

    def test_event_breakdown_matches_event_formula(self):
        text = read(EVENT)
        score = text.split("\n@EVENT_BOARD_CALC_HAKKIICHI\n", 1)[1].split("\n@", 1)[0]
        breakdown = text.split("\n@EVENT_BOARD_SHOW_SCORE\n", 1)[1].split("\n@", 1)[0]
        score_rules, separator, _ = score.partition("\tLOCAL:1 += LOCAL:8\n")
        self.assertTrue(separator)
        breakdown_rules, separator, _ = breakdown.partition("\tPRINTFORML %NAME:Z,")
        self.assertTrue(separator)
        self.assertIn("カード {LOCAL:3, 5}pt", breakdown)

        def card_rules(section: str) -> list[str]:
            _, separator, rules = section.partition(NORMALIZED_CARD_TOTAL)
            self.assertTrue(separator)
            assignments = [line.split(";", 1)[0].strip() for line in rules.splitlines()]
            return [line for line in assignments if line]

        score_rules = card_rules(score_rules.replace("LOCAL:8", "LOCAL:3"))
        self.assertIn("LOCAL:3 = LOCAL:4 * LOCAL:7", score_rules)
        self.assertEqual(score_rules, card_rules(breakdown_rules))

    def test_files_are_cp932_crlf(self):
        for path in (EVENT, GACHA, DECK):
            raw = path.read_bytes()
            self.assertNotIn(b"\n", raw.replace(b"\r\n", b""), path.name)
            raw.decode("cp932")


if __name__ == "__main__":
    unittest.main()

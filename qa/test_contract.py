"""Static prompt-contract and exported artifact regression tests. No model/API."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["TITLE", "LYRICS", "STYLE PROMPT", "AVOID / NEGATIVE PROMPT", "S-COVER"]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")

def fields(text):
    matches = list(re.finditer(r"^--- ([A-Z /-]+) ---\s*$", text, re.M))
    if [m.group(1) for m in matches] != FIELDS:
        raise ValueError("Missing, duplicate or out-of-order export section")
    out = {m.group(1): text[m.end():matches[i+1].start() if i+1 < len(matches) else len(text)].strip()
           for i, m in enumerate(matches)}
    if not all(out.values()) or len(out["LYRICS"]) > 3000:
        raise ValueError("Empty field or Lyrics exceeds 3000 characters")
    cover = out["S-COVER"]
    required = ("Size: 1024 × 1024 px", "Aspect ratio: 1:1", "Simplified ratio: 1:1")
    if not all(re.search(r"^" + re.escape(x) + r"$", cover, re.M) for x in required):
        raise ValueError("Invalid S-COVER dimensions")
    return out

class Contract(unittest.TestCase):
    def setUp(self):
        self.cz = read("prompts/chatgpt-project-instructions.md")
        self.en = read("en/prompts/chatgpt-project-instructions.md")
        self.agents = read("AGENTS.md")

    def both(self, cz, en=None):
        self.assertIn(cz, self.cz)
        self.assertIn(en or cz, self.en)

    def test_instruction_budget_and_authority(self):
        for prompt in (self.cz, self.en):
            self.assertLessEqual(len(prompt), 8000)
            self.assertIn("AGENTS.md", prompt)
        for word in ("GitHub origin/main", "CHECKPOINT", "pinned revision", "Never fabricate"):
            self.assertIn(word, self.agents)

    def test_six_stages_four_roles(self):
        for prompt, expected in ((self.cz, ["KRITIK", "HUDEBNÍK", "BÁSNÍK", "PROMPTER", "KRITIK", "KRITIK"]),
                                 (self.en, ["CRITIC", "MUSICIAN", "POET", "PROMPTER", "CRITIC", "CRITIC"])):
            steps = re.findall(r"^([1-6])\. \*\*([^*]+)\*\*", prompt, re.M)
            self.assertEqual([n for n, _ in steps], list("123456"))
            self.assertEqual([x.split(" —")[0] for _, x in steps], expected)
        roles = {p.stem for p in (ROOT/"prompts/roles").glob("*.md")}
        self.assertEqual(roles, {"critic", "musician", "poet", "prompter", "user"})

    def test_go_gate_and_empty_brief(self):
        self.both("Bez samostatného", "Only a standalone, trimmed, case-insensitive")
        self.both("Nejdřív napiš brief", "Send a brief first")
        self.both("open_decision: awaiting_go")
        self.both("bez ohledu na velikost písmen", "case-insensitive")

    def test_round_counts(self):
        for prompt in (self.cz, self.en):
            for token in ("94 BPM", "[Verse 2]", "1..total_rounds", "Reject explicit nonpositive/noninteger rounds"):
                self.assertIn(token, prompt)
        self.both("bez platného údaje použij", "without a valid count use")
        self.both("bez otázek mezi nimi", "without questions between rounds")

    def test_gate_and_correction_limit(self):
        self.both("samostatný final gate", "separate final gate")
        self.both("nejvýše třikrát po prvním FAIL", "up to three additional attempts after the initial FAIL")
        self.both("After 3 failed final corrections, stop: NAK + unresolved errors, no cover/success.")
        self.both("final_gate: pass")
        self.assertIn("NAK", read("workflows/short-commands.md"))
        self.assertIn("NAK", read("en/workflows/short-commands.md"))

    def test_quality_and_final_fields(self):
        self.both("vadné rýmy", "defective rhyme")
        self.both("3000 znaků", "3,000 characters")
        self.both("fifty grand")
        self.both("Avoid (automatický FAIL)", "Avoid (automatic FAIL)")
        for prompt in (self.cz, self.en):
            self.assertEqual(re.findall(r"^--- ([A-Z /-]+) ---$", prompt, re.M), FIELDS)
            for item in ("1024 × 1024 px", "Aspect ratio: 1:1", "Simplified ratio: 1:1"):
                self.assertIn(item, prompt)
        self.assertIn("final_gate: pass", read("prompts/roles/prompter.md"))

    def test_checklist_coverage_and_no_conflicting_test_23(self):
        q = read("qa/prompt-regression-checklist.md")
        self.assertEqual([int(x) for x in re.findall(r"^## Test (\d+)", q, re.M)], list(range(1,37)))
        self.assertNotIn("počet oprav je omezen", q)
        self.assertIn("Exhausted final gate", q)
        self.assertIn("invalid round count and checkpoint", q)

    def test_actual_reference_export(self):
        result = fields(read("examples/cena-jednego-switu.md"))
        self.assertEqual(result["TITLE"], "Cena jednego świtu")
        self.assertIn("Text: " + result["TITLE"], result["S-COVER"])
        # The reference's style uses three simple sentences. This does not judge language/quality.
        self.assertEqual(len(re.findall(r"[.!?](?=\s|$)", result["STYLE PROMPT"])), 3)

    def test_reference_mutations_are_rejected(self):
        original = read("examples/cena-jednego-switu.md")
        for changed in (
            original.replace("--- AVOID / NEGATIVE PROMPT ---", "--- OTHER ---"),
            original.replace("--- LYRICS ---", "--- LYRICS ---\n" + "x"*3001),
            original.replace("Size: 1024 × 1024 px", "Size: 1024 × 768 px"),
            original.replace("--- TITLE ---", "--- TITLE ---\n--- TITLE ---"),
            original.replace(fields(original)["AVOID / NEGATIVE PROMPT"], ""),
        ):
            with self.subTest(case=changed[:100]):
                with self.assertRaises(ValueError):
                    fields(changed)

if __name__ == "__main__":
    unittest.main(verbosity=2)

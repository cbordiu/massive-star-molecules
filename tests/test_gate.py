"""The human check after screening is a gate (pipeline/gate.py, docs/protocol.md v4: two screeners)."""

import json
import unittest

import fixtures as F

import gate

YEAR = 2099


def decisions(n_incl=2, n_maybe=1, n_excl=40):
    d = {f"{YEAR}INC{i:04d}.......A": "include" for i in range(n_incl)}
    d |= {f"{YEAR}MAY{i:04d}.......A": "maybe" for i in range(n_maybe)}
    d |= {f"{YEAR}EXC{i:04d}.......A": "exclude" for i in range(n_excl)}
    return d


class Gate(unittest.TestCase):
    def setUp(self):
        self.d = decisions()
        self.ydir = F.write_year(F.tempdir(), YEAR, self.d)
        self.assertTrue(gate.write_check(self.ydir))
        self.rows = gate.read_check(self.ydir)
        self.excl = sorted(b for b in self.rows if self.d[b] == "exclude")

    def test_check_lists_every_inclusion_and_a_sample_of_exclusions(self):
        passed = {b for b, v in self.d.items() if v != "exclude"}
        self.assertTrue(passed <= set(self.rows))
        self.assertEqual(len(self.excl), 10)  # 43 hits > 30: 10% of 40, minimum 10

    def test_sample_is_reproducible(self):
        other = F.write_year(F.tempdir(), YEAR, self.d)
        gate.write_check(other)
        self.assertEqual(sorted(gate.read_check(other)), sorted(self.rows))

    def test_check_is_never_overwritten(self):
        F.fill_check(self.ydir, {})
        self.assertFalse(gate.write_check(self.ydir))
        self.assertTrue(all(v == "agree" for v, _ in gate.read_check(self.ydir).values()))

    def test_small_year_checks_every_exclusion(self):
        d = decisions(n_excl=12)
        ydir = F.write_year(F.tempdir(), YEAR, d)
        gate.write_check(ydir)
        self.assertEqual(sum(d[b] == "exclude" for b in gate.read_check(ydir)), 12)

    def test_not_drawn_before_screening_is_complete(self):
        ydir = F.write_year(F.tempdir(), YEAR, decisions())
        lines = (ydir / "screening.jsonl").read_text().splitlines()
        (ydir / "screening.jsonl").write_text("\n".join(lines[:-1]) + "\n")
        self.assertFalse(gate.write_check(ydir))
        self.assertFalse(gate.status(ydir)["passed"])

    def test_year_without_hits_passes_with_nothing_to_read(self):
        ydir = F.write_year(F.tempdir(), YEAR, {})
        st = gate.status(ydir)
        self.assertTrue(st["passed"])
        self.assertEqual((st["state"], st["to_fulltext"]), ("no hits", []))

    def test_pending_until_every_row_has_a_verdict(self):
        F.fill_check(self.ydir, {}, default="")
        st = gate.status(self.ydir)
        self.assertFalse(st["passed"])
        self.assertEqual(st["to_fulltext"], [])

    def test_passes_with_all_agree(self):
        F.fill_check(self.ydir, {})
        st = gate.status(self.ydir)
        self.assertTrue(st["passed"])
        self.assertEqual(set(st["to_fulltext"]), {b for b, v in self.d.items() if v != "exclude"})

    def test_overturned_inclusion_is_dropped_and_one_exclusion_added(self):
        incl = next(b for b, v in self.d.items() if v == "include")
        F.fill_check(self.ydir, {incl: "overturn", self.excl[0]: "overturn"})
        st = gate.status(self.ydir)
        self.assertTrue(st["passed"])
        self.assertNotIn(incl, st["to_fulltext"])
        self.assertIn(self.excl[0], st["to_fulltext"])

    def test_accept_reads_as_agree(self):
        F.fill_check(self.ydir, {}, default="accept")
        self.assertTrue(gate.status(self.ydir)["passed"])

    def test_unknown_verdict_keeps_the_gate_closed(self):
        F.fill_check(self.ydir, {}, default="maybe?")
        st = gate.status(self.ydir)
        self.assertFalse(st["passed"])
        self.assertIn("unrecognised", st["state"])

    def test_overturn_without_note_keeps_the_gate_closed(self):
        F.fill_check(self.ydir, {self.excl[0]: "overturn"}, note="")
        self.assertIn("needs a note", gate.status(self.ydir)["state"])

    def test_two_overturned_exclusions_fail_the_year(self):
        F.fill_check(self.ydir, {self.excl[0]: "overturn", self.excl[1]: "overturn"})
        st = gate.status(self.ydir)
        self.assertFalse(st["passed"])
        self.assertIn("re-screen", st["state"])


class TwoScreeners(unittest.TestCase):
    """Protocol v4: B screens independently; either one passing sends a paper to the check."""

    def setUp(self):
        self.d = decisions()
        self.excl = sorted(b for b, v in self.d.items() if v == "exclude")
        self.b = dict(self.d) | {self.excl[0]: "maybe"}  # B passes one paper A excluded
        self.ydir = F.write_year(F.tempdir(), YEAR, self.d, self.b)
        self.assertTrue(gate.write_check(self.ydir))

    def test_not_drawn_until_b_has_screened_every_hit(self):
        ydir = F.write_year(F.tempdir(), YEAR, self.d, b={})
        self.assertFalse(gate.write_check(ydir))
        st = gate.status(ydir)
        self.assertFalse(st["passed"])
        self.assertIn("screener B: 0/43", st["state"])

    def test_paper_passed_by_either_is_listed_and_marked_split(self):
        text = (self.ydir / "human_check.md").read_text()
        row = next(l for l in text.splitlines() if self.excl[0] in l)
        self.assertIn("**split** A exclude EX-TARGET; B maybe MAYBE", row)
        self.assertEqual(gate.check_rows(self.ydir)[self.excl[0]][2], "pass")
        F.fill_check(self.ydir, {})
        self.assertIn(self.excl[0], gate.status(self.ydir)["to_fulltext"])

    def test_sample_is_drawn_from_joint_exclusions_only(self):
        rows = gate.check_rows(self.ydir)
        sampled = [b for b, (_, _, sec) in rows.items() if sec == "exclusion"]
        self.assertEqual(len(sampled), 10)  # 39 joint exclusions: minimum 10
        self.assertNotIn(self.excl[0], sampled)

    def test_errors_are_scored_per_screener(self):
        F.fill_check(self.ydir, {self.excl[0]: "overturn"})  # the check drops B's extra pass
        err = gate.screener_errors(self.ydir)
        self.assertEqual(err["B"]["false_pass"], [self.excl[0]])
        self.assertEqual(err["A"], {"checked": len(gate.read_check(self.ydir)), "false_pass": [], "false_exclusion": []})

    def test_kappa(self):
        self.assertAlmostEqual(gate.kappa([True, True, False, False], [True, False, False, False]), 0.5)
        self.assertEqual(gate.kappa([True, False], [True, False]), 1.0)
        self.assertIsNone(gate.kappa([False, False], [False, False]))


class Masers(unittest.TestCase):
    """Protocol v5: maser-only papers are in scope; the screening code EX-MASER is routed to full text."""

    def setUp(self):
        self.d = decisions()
        self.maser = sorted(b for b, v in self.d.items() if v == "exclude")[0]
        self.ydir = F.write_year(F.tempdir(), YEAR, self.d)
        lines = [json.loads(l) for l in (self.ydir / "screening.jsonl").read_text().splitlines()]
        for l in lines:
            if l["bibcode"] == self.maser:
                l["code"] = "EX-MASER"
        (self.ydir / "screening.jsonl").write_text("".join(json.dumps(l) + "\n" for l in lines))

    def test_maser_paper_is_listed_as_passed_and_marked(self):
        self.assertTrue(gate.write_check(self.ydir))
        rows = gate.check_rows(self.ydir)
        self.assertEqual(rows[self.maser][2], "pass")
        row = next(l for l in (self.ydir / "human_check.md").read_text().splitlines() if self.maser in l)
        self.assertIn("**maser**", row)
        F.fill_check(self.ydir, {})
        self.assertIn(self.maser, gate.status(self.ydir)["to_fulltext"])

    def test_filled_check_gets_the_maser_paper_appended(self):
        plain = F.write_year(F.tempdir(), YEAR, self.d)
        gate.write_check(plain)
        F.fill_check(plain, {})
        (plain / "screening.jsonl").write_text((self.ydir / "screening.jsonl").read_text())
        self.assertTrue(gate.write_check(plain))
        self.assertIn("Added after the check was filled", (plain / "human_check.md").read_text())
        self.assertEqual(gate.check_rows(plain)[self.maser][2], "pass")
        self.assertFalse(gate.status(plain)["passed"])

    def test_overturned_maser_exclusion_is_not_asked_again(self):
        plain = F.write_year(F.tempdir(), YEAR, self.d)
        gate.write_check(plain)
        sampled = sorted(b for b, (_, _, sec) in gate.check_rows(plain).items() if sec == "exclusion")
        lines = [json.loads(l) for l in (plain / "screening.jsonl").read_text().splitlines()]
        for l in lines:
            if l["bibcode"] == sampled[0]:
                l["code"] = "EX-MASER"
        F.fill_check(plain, {sampled[0]: "overturn"})
        (plain / "screening.jsonl").write_text("".join(json.dumps(l) + "\n" for l in lines))
        gate.write_check(plain)
        rows = [l for l in (plain / "human_check.md").read_text().splitlines() if l.startswith(f"| ") and f"| {sampled[0]} |" in l]
        self.assertEqual(len(rows), 1)
        F.fill_check(plain, {sampled[0]: "overturn"})  # the sample top-up row
        st = gate.status(plain)
        self.assertTrue(st["passed"], st["state"])
        self.assertIn(sampled[0], st["to_fulltext"])

    def test_unfilled_check_is_redrawn_only_when_it_changes(self):
        self.assertTrue(gate.write_check(self.ydir))
        self.assertFalse(gate.write_check(self.ydir))


class Retroactive(unittest.TestCase):
    """Years checked under v3 (screener A alone) get B afterwards."""

    def v3_year(self, fill: bool):
        d = decisions()
        ydir = F.write_year(F.tempdir(), YEAR, d, b={})
        lines = map(json.loads, (ydir / "screening.jsonl").read_text().splitlines())  # v3 lines carry no screener id
        (ydir / "screening.jsonl").write_text("".join(
            json.dumps(F.screening_line(l["bibcode"], l["decision"], None)) + "\n" for l in lines))
        F.add_screening(ydir, d, "B")
        self.assertTrue(gate.write_check(ydir))
        text = (ydir / "human_check.md").read_text().replace(gate.V4_MARK, "Drawn under v3:")
        (ydir / "human_check.md").write_text(text)
        if fill:
            F.fill_check(ydir, {})
        return d, ydir

    def test_lines_without_an_id_are_screener_a(self):
        d, ydir = self.v3_year(fill=False)
        self.assertEqual(len(gate.screening(ydir, "A")), len(d))

    def test_unfilled_v3_check_is_redrawn(self):
        _, ydir = self.v3_year(fill=False)
        self.assertTrue(gate.write_check(ydir))
        self.assertIn(gate.V4_MARK, (ydir / "human_check.md").read_text())

    def test_filled_check_is_extended_and_keeps_its_verdicts(self):
        d, ydir = self.v3_year(fill=True)
        before = gate.check_rows(ydir)
        sampled = sorted(b for b, (_, _, sec) in before.items() if sec == "exclusion")
        unsampled = next(b for b, v in sorted(d.items()) if v == "exclude" and b not in before)
        F.add_screening(ydir, {unsampled: "include", sampled[0]: "maybe"}, "B")  # B re-run: two new passes
        self.assertTrue(gate.write_check(ydir))
        after = gate.check_rows(ydir)
        self.assertEqual({b: after[b] for b in before}, before)  # verdicts and sections kept
        self.assertEqual(after[unsampled][2], "pass")
        self.assertEqual(sum(sec == "exclusion" and b != sampled[0] for b, (_, _, sec) in after.items()), 10)  # topped up
        self.assertFalse(gate.status(ydir)["passed"])  # new rows wait for verdicts
        self.assertFalse(gate.write_check(ydir))  # nothing more to add
        F.fill_check(ydir, {sampled[0]: "agree"})
        to_ft = gate.status(ydir)["to_fulltext"]
        self.assertIn(unsampled, to_ft)
        self.assertNotIn(sampled[0], to_ft)  # its v3 verdict (keep excluded) stands


if __name__ == "__main__":
    unittest.main()

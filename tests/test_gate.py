"""The human check after screening is a gate (pipeline/gate.py, docs/protocol.md v3)."""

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


if __name__ == "__main__":
    unittest.main()

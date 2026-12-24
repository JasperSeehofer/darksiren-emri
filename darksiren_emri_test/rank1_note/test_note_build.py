"""Tests of the note's build (paper/rank1_note/build.py).

T1 to T9 each build a tiny fixture repository in a temp folder. T10 runs ``build.py --check``
on the real tree: it turns red when a result file, an approval or the note itself moves.
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

REPO = Path(__file__).resolve().parents[2]
BUILD = REPO / "paper" / "rank1_note" / "build.py"

LEDGER_ROW = '| 2026-01-02 | abc | presented | APPROVED (author, card x, 09:00: "Approve it") | x | Supersedes the PENDING-AUTHOR row. |'
TEMPLATE = """# A toy note

Fitted freely, the model gives {{fit-free-h}} ± {{fit-free-sd}}; the truth is {{truth-h}}.
The factor is {{factor}}, and the check ended {{word}}.

![figure](figure.svg)

## The model in one page

Flat below redshift 3.0. The spread is {{spread}}.
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class Fixture:
    """A small repository with one JSON result, one prose result, a ledger and a note."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.note = root / "paper" / "rank1_note"
        self.result = root / "results" / "toy" / "out.json"
        self.prose = root / "results" / "toy" / "READOUT.md"
        self.ledger = root / "docs" / "gates" / "PHYSICS-GATE-LEDGER.md"
        for folder in (self.note, self.result.parent, self.ledger.parent):
            folder.mkdir(parents=True)
        self.result.write_text(
            json.dumps({"h": 0.3759, "sd": 0.0421, "R/x": [1.312, 3.1824], "word": "UNDEFINED"})
        )
        self.prose.write_text(
            "# Read-out\n\nmeasured from the truth 0.73\nspread 0.061 of 32 sets\n"
        )
        self.ledger.write_text(f"# Ledger\n\n{LEDGER_ROW}\n")
        self.template = TEMPLATE
        self.data: dict[str, Any] = {
            "approvals": [
                {
                    "id": "A-TOY",
                    "words": "Approve it",
                    "card": "x",
                    "time": "2026-01-02 09:00",
                    "ledger_sha256": sha(LEDGER_ROW.encode()),
                    "covers": ["results/toy/"],
                    "excludes": ["results/toy/POSTHOC.md"],
                }
            ],
            "literals": [{"text": "redshift 3.0", "reason": "integration range, a definition"}],
            "figure": {
                "curve": [["width-a", "factor-a"], ["width-b", "factor"]],
                "curve_error": ["factor", "fit-free-sd"],
                "line": "factor-a",
                "truth": "truth-h",
                "fits": [{"label": "free fit", "mean": "fit-free-h", "sd": "fit-free-sd"}],
            },
            "claims": [
                self.claim("fit-free-h", "0.376", "/h", 3),
                self.claim("fit-free-sd", "0.042", "/sd", 3),
                self.claim("factor-a", "1.31", "/R~1x/0", 2),
                self.claim("factor", "3.18", "/R~1x/1", 2),
                self.claim("width-a", "0.4", "/h", 1),
                self.claim("width-b", "37.6", "/h", 1, scale=100),
                self.claim("word", "undefined", "/word", None),
                self.claim("truth-h", "0.73", "measured from the truth 0.73", None),
                self.claim("spread", "0.061", "spread 0.061 of 32 sets", None),
            ],
        }

    def claim(
        self, cid: str, printed: str, at: str, digits: int | None, **extra: Any
    ) -> dict[str, Any]:
        path = self.result if at.startswith("/") else self.prose
        return {
            "id": cid,
            "sentence": f"what {cid} says",
            "printed": printed,
            "unit": "none",
            "file": str(path.relative_to(self.root)),
            "sha256": sha(path.read_bytes()),
            "at": at,
            "round": digits,
            "approved": "yes",
            "approval": "A-TOY",
            "caveat": "",
            **extra,
        }

    def row(self, cid: str) -> dict[str, Any]:
        row: dict[str, Any] = next(c for c in self.data["claims"] if c["id"] == cid)
        return row

    def run(self, *flags: str) -> subprocess.CompletedProcess[str]:
        (self.note / "claims.json").write_text(json.dumps(self.data))
        (self.note / "NOTE.template.md").write_text(self.template)
        return subprocess.run(
            [sys.executable, str(BUILD), "--root", str(self.root), *flags],
            capture_output=True,
            text=True,
            check=False,
        )

    def refused(self, *needles: str) -> None:
        """The build stops, says why, and leaves no note behind."""
        done = self.run()
        assert done.returncode == 1, done.stdout + done.stderr
        for needle in needles:
            assert needle in done.stderr
        assert not (self.note / "NOTE.md").exists()


@pytest.fixture
def toy(tmp_path: Path) -> Fixture:
    return Fixture(tmp_path)


def test_t0_the_unchanged_fixture_builds(toy: Fixture) -> None:
    done = toy.run()
    assert done.returncode == 0, done.stderr
    text = (toy.note / "NOTE.md").read_text()
    assert "gives 0.376 ± 0.042; the truth is 0.73" in text
    assert "{{" not in text
    page = (toy.note / "NOTE.html").read_text()
    assert sha(text.encode()) in page
    assert "<svg" in page


@pytest.mark.parametrize(
    ("cid", "wrong"),
    [("factor", "3.19"), ("factor", "3.2"), ("word", "calibrated"), ("spread", "0.06")],
)
def test_t1_a_printed_value_that_differs_from_its_file_fails(
    toy: Fixture, cid: str, wrong: str
) -> None:
    toy.row(cid)["printed"] = wrong
    toy.refused(cid, wrong)


def test_t1_a_prose_line_must_occur_exactly_once(toy: Fixture) -> None:
    toy.prose.write_text(toy.prose.read_text() + "spread 0.061 of 32 sets\n")
    for cid in ("truth-h", "spread"):
        toy.row(cid)["sha256"] = sha(toy.prose.read_bytes())
    toy.refused("spread", "2 times")


def test_t2_a_result_file_changed_by_one_byte_fails(toy: Fixture) -> None:
    toy.result.write_bytes(toy.result.read_bytes() + b"\n")
    toy.refused("results/toy/out.json", "fit-free-h", "factor", "word")


@pytest.mark.parametrize("change", ["no", "missing-approval", "unknown-approval"])
def test_t3_a_claim_without_approval_fails(toy: Fixture, change: str) -> None:
    row = toy.row("factor")
    if change == "no":
        row["approved"] = "no"
    elif change == "missing-approval":
        del row["approval"]
    else:
        row["approval"] = "A-NOBODY"
    toy.refused("factor", "approv")


@pytest.mark.parametrize("change", ["gone", "changed", "pending"])
def test_t4_the_ledger_line_must_stand_as_approved(toy: Fixture, change: str) -> None:
    if change == "gone":
        toy.ledger.write_text("# Ledger\n")
    elif change == "changed":
        toy.ledger.write_text(toy.ledger.read_text().replace("abc", "abd"))
    else:
        pending = LEDGER_ROW.replace(
            'APPROVED (author, card x, 09:00: "Approve it")', "PENDING-AUTHOR"
        )
        toy.ledger.write_text(f"# Ledger\n\n{pending}\n")
        toy.data["approvals"][0]["ledger_sha256"] = sha(pending.encode())
    toy.refused("A-TOY")


@pytest.mark.parametrize("name", ["results/other/out.json", "results/toy/POSTHOC.md"])
def test_t4_a_file_the_approval_does_not_cover_fails(toy: Fixture, name: str) -> None:
    path = toy.root / name
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(toy.result.read_bytes() if name.endswith("json") else b"factor 3.18\n")
    toy.row("factor").update(
        file=name,
        sha256=sha(path.read_bytes()),
        at="/R~1x/1" if name.endswith("json") else "factor 3.18",
    )
    toy.refused("factor", name, "A-TOY")


def test_t5_an_undeclared_digit_fails_with_its_line(toy: Fixture) -> None:
    toy.template = TEMPLATE.replace("The spread is", "About 7 of them. The spread is")
    toy.refused("NOTE.template.md:10", "7")


def test_t5_a_literal_covers_only_as_many_places_as_it_declares(toy: Fixture) -> None:
    toy.template = TEMPLATE + "\nAgain below redshift 3.0.\n"
    toy.refused("redshift 3.0")


def test_t6_an_unknown_id_fails(toy: Fixture) -> None:
    toy.template = TEMPLATE + "\n{{nobody}}\n"
    toy.refused("nobody")


def test_t6_an_unused_claim_fails(toy: Fixture) -> None:
    toy.template = TEMPLATE.replace("The spread is {{spread}}.", "")
    toy.refused("spread")


def test_t7_the_misfit_must_stand_before_the_discussion(toy: Fixture) -> None:
    line = TEMPLATE.splitlines()[2]
    toy.template = TEMPLATE.replace(line, "") + f"\n{line}\n"
    toy.refused("fit-free-h", "before")


@pytest.mark.parametrize("name", ["NOTE.md", "figure.svg", "NOTE.html"])
def test_t8_a_hand_edited_output_fails_the_check(toy: Fixture, name: str) -> None:
    assert toy.run().returncode == 0
    path = toy.note / name
    path.write_text(path.read_text().replace("0.376", "0.730"))
    done = toy.run("--check")
    assert done.returncode == 1
    assert name in done.stderr


def test_t9_two_builds_agree_and_the_check_writes_nothing(toy: Fixture) -> None:
    names = ("NOTE.md", "figure.svg", "NOTE.html")
    assert toy.run().returncode == 0
    first = [(toy.note / n).read_bytes() for n in names]
    assert toy.run().returncode == 0
    assert [(toy.note / n).read_bytes() for n in names] == first
    before = {p: p.stat().st_mtime_ns for p in toy.root.rglob("*")}
    done = toy.run("--check")
    assert done.returncode == 0, done.stderr
    after = {p: p.stat().st_mtime_ns for p in toy.root.rglob("*")}
    changed = {p.name for p in before if after.get(p) != before[p]}
    assert changed <= {"claims.json", "NOTE.template.md"}  # rewritten by the fixture itself
    assert set(after) == set(before)


def test_t10_the_note_in_this_repository_is_true() -> None:
    done = subprocess.run(
        [sys.executable, str(BUILD), "--root", str(REPO), "--check"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr

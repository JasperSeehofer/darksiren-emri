"""Guard of the two append-only logs that git merges with ``merge=union``.

Union keeps the added lines of both sides, so two rounds that each add at the end of a log merge
without a clash. It also hides one thing: when two rounds change the same old line, both versions
stay and git says nothing. ``append_only_pins.json`` guards that. It holds the sha256 of the first
lines of each log and has no union rule itself, so two rounds that both renew a pin clash there.

The real tree is only read as files, never through its git history. The merges run in toy
repositories in a temp folder.
"""

import hashlib
import io
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
THREAD = ".planning/research/THREAD.md"
LEDGER = "docs/gates/PHYSICS-GATE-LEDGER.md"
PINS = "darksiren_emri_test/repo_hygiene/append_only_pins.json"
RULES = [f"{THREAD} merge=union", f"{LEDGER} merge=union"]
#: A line that starts like this may stand only once in its file.
UNIQUE_PREFIX = {THREAD: "## ", LEDGER: "| 20"}


# --- the checks: plain functions of a root folder ---------------------------------------------


def head_sha256(root: Path, name: str, lines: int) -> str:
    """sha256 over the first ``lines`` lines of a file, with their line ends."""
    with io.BytesIO((root / name).read_bytes()) as stream:
        return hashlib.sha256(b"".join(stream.readlines()[:lines])).hexdigest()


def pin_problems(root: Path) -> list[str]:
    """One message for each log whose pinned first lines are not the pinned bytes."""
    problems: list[str] = []
    for name, pin in json.loads((root / PINS).read_text(encoding="utf-8")).items():
        found = head_sha256(root, name, pin["lines"])
        if found != pin["sha256"]:
            problems.append(
                f"{name}: the first {pin['lines']} lines have the new sha256 {found}. "
                f"Renew the pin in {PINS} only if an old line was changed on purpose."
            )
    return problems


def duplicate_lines(root: Path) -> list[str]:
    """Headings of the thread and rows of the ledger that stand more than once."""
    problems: list[str] = []
    for name, prefix in UNIQUE_PREFIX.items():
        lines = (root / name).read_text(encoding="utf-8").splitlines()
        counts = Counter(line.rstrip() for line in lines if line.startswith(prefix))
        problems += [f"{name}: stands {n} times: {line}" for line, n in counts.items() if n > 1]
    return problems


def rule_lines(root: Path) -> list[str]:
    """The lines of ``.gitattributes`` that are neither blank nor a comment."""
    path = root / ".gitattributes"
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line for line in lines if line.strip() and not line.startswith("#")]


# --- the real tree ----------------------------------------------------------------------------


def test_gitattributes_holds_exactly_the_two_union_rules() -> None:
    assert rule_lines(REPO) == RULES


def test_both_logs_are_pinned() -> None:
    assert set(json.loads((REPO / PINS).read_text(encoding="utf-8"))) == {THREAD, LEDGER}


def test_old_lines_of_the_logs_are_the_pinned_ones() -> None:
    problems = pin_problems(REPO)
    assert not problems, "\n".join(problems)


def test_no_heading_and_no_row_stands_twice() -> None:
    problems = duplicate_lines(REPO)
    assert not problems, "\n".join(problems)


# --- the toy repository -----------------------------------------------------------------------

OLD = {
    THREAD: "# Toy thread\n\n## First section\n\n- **One:** an old line.\n- **Two:** the last.\n",
    LEDGER: "# Toy ledger\n\n| date | target |\n|---|---|\n| 2001-01-01 | first.py |\n",
}
OLD_LINE = "- **One:** an old line."
ADDED = {
    "a": {
        THREAD: "\n## Section of a\n\nWhat a did.\n\n- **Found:** a thing.\n- **Open:** nothing.\n",
        LEDGER: "| 2001-02-01 | a.py |\n",
    },
    "b": {
        THREAD: "\n## Section of b\n\n- **Found:** another thing.\n",
        LEDGER: "| 2001-02-02 | b.py |\n",
    },
}


class Toy:
    """A git repository with a small copy of both logs, a pin file and the round's own rule."""

    def __init__(self, base: Path, *, with_rule: bool) -> None:
        self.root = base / "repo"
        self.root.mkdir()
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env |= {
            "GIT_CONFIG_GLOBAL": "/dev/null",
            "GIT_CONFIG_NOSYSTEM": "1",
            "HOME": str(base),
        }
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "toy")
        self.git("config", "user.email", "toy@example.invalid")
        for name, text in OLD.items():
            self.write(name, text)
        self.renew_pins()
        # Without the file in the real tree the toy has no rule either, and the merges clash.
        if with_rule and (REPO / ".gitattributes").exists():
            self.write(".gitattributes", (REPO / ".gitattributes").read_text(encoding="utf-8"))
        self.commit("base")

    def run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", "-C", str(self.root), *args],
            env=self.env,
            capture_output=True,
            text=True,
            check=False,
            timeout=60,
        )

    def git(self, *args: str) -> str:
        done = self.run(*args)
        assert done.returncode == 0, f"git {' '.join(args)}\n{done.stdout}{done.stderr}"
        return done.stdout

    def read(self, name: str) -> str:
        return (self.root / name).read_text(encoding="utf-8")

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def renew_pins(self) -> None:
        pins: dict[str, dict[str, int | str]] = {}
        for name, text in OLD.items():
            lines = len(text.splitlines())
            pins[name] = {"lines": lines, "sha256": head_sha256(self.root, name, lines)}
        self.write(PINS, json.dumps(pins, indent=2) + "\n")

    def commit(self, message: str) -> None:
        self.git("add", "--all")
        self.git("commit", "-q", "-m", message)

    def branch_that_adds(self, branch: str) -> None:
        self.git("checkout", "-q", "-b", branch, "main")
        for name, text in ADDED[branch].items():
            self.write(name, self.read(name) + text)
        self.commit(f"{branch} adds")

    def branch_that_edits(self, branch: str, *, renew: bool) -> None:
        self.git("checkout", "-q", "-b", branch, "main")
        self.write(THREAD, self.read(THREAD).replace(OLD_LINE, f"{OLD_LINE} Changed by {branch}."))
        if renew:
            self.renew_pins()
        self.commit(f"{branch} edits")

    def merge(self, *branches: str) -> list[str]:
        """Merge the branches into main one by one; the files of the first clash, or none."""
        self.git("checkout", "-q", "main")
        for branch in branches:
            done = self.run("merge", "-q", "--no-ff", "-m", f"merge {branch}", branch)
            if done.returncode != 0:
                clashed = self.git("diff", "--name-only", "--diff-filter=U").split()
                assert clashed, f"merge failed without a clash: {done.stdout}{done.stderr}"
                return sorted(clashed)
        return []


def solid(text: str) -> list[str]:
    """The non-blank lines."""
    return [line for line in text.splitlines() if line.strip()]


ORDERS = [("a", "b"), ("b", "a")]


@pytest.mark.parametrize("order", ORDERS)
def test_two_adding_branches_merge_clean_with_the_rule(
    tmp_path: Path, order: tuple[str, str]
) -> None:
    toy = Toy(tmp_path, with_rule=True)
    for branch in order:
        toy.branch_that_adds(branch)
    assert toy.merge(*order) == []
    for name, old in OLD.items():
        # Whole blocks, in the order of the merges: nothing lost, doubled or torn apart.
        expected = solid(old) + [line for branch in order for line in solid(ADDED[branch][name])]
        assert solid(toy.read(name)) == expected
    assert pin_problems(toy.root) == []
    assert duplicate_lines(toy.root) == []


@pytest.mark.parametrize("order", ORDERS)
def test_two_adding_branches_clash_without_the_rule(tmp_path: Path, order: tuple[str, str]) -> None:
    toy = Toy(tmp_path, with_rule=False)
    for branch in order:
        toy.branch_that_adds(branch)
    assert toy.merge(*order) == sorted([THREAD, LEDGER])


def test_union_hides_two_edits_of_one_line_and_the_pin_reports_them(tmp_path: Path) -> None:
    toy = Toy(tmp_path, with_rule=True)
    for branch in ("a", "b"):
        toy.branch_that_edits(branch, renew=False)
    assert toy.merge("a", "b") == []
    assert toy.read(THREAD).count(OLD_LINE) == 2  # both versions stayed, git said nothing
    assert duplicate_lines(toy.root) == []  # the duplicate check does not see it
    problems = pin_problems(toy.root)
    assert len(problems) == 1
    lines = len(OLD[THREAD].splitlines())
    assert problems[0].startswith(f"{THREAD}: ")
    assert head_sha256(toy.root, THREAD, lines) in problems[0]
    assert "only if an old line was changed on purpose" in problems[0]


def test_two_renewed_pins_clash_in_the_pin_file(tmp_path: Path) -> None:
    toy = Toy(tmp_path, with_rule=True)
    for branch in ("a", "b"):
        toy.branch_that_edits(branch, renew=True)
        assert pin_problems(toy.root) == []  # each round is right on its own
    assert toy.merge("a", "b") == [PINS]


def test_duplicate_check_reports_a_heading_and_a_row(tmp_path: Path) -> None:
    for name, text in OLD.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True)
        path.write_text(text + solid(text)[-1] + "\n## First section\n", encoding="utf-8")
    problems = duplicate_lines(tmp_path)
    assert [problem.split(":")[0] for problem in problems] == [THREAD, LEDGER]

"""Build the note from its claims file, or check that the committed note is still true.

    python paper/rank1_note/build.py           # write NOTE.md, figure.svg, NOTE.html
    python paper/rank1_note/build.py --check   # write nothing; exit 1 when anything moved

Inputs: ``claims.json`` (every number, with its result file, that file's sha256 and the owner's
approval) and ``NOTE.template.md`` (the text, with ``{{claim-id}}`` where a number stands).
The build stops when a number differs from its file, when a file changed, when an approval is
missing, or when the text holds a digit that nobody declared. Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

NOTE = Path("paper/rank1_note")
LEDGER = Path("docs/gates/PHYSICS-GATE-LEDGER.md")
BLOB = "https://github.com/JasperSeehofer/darksiren-emri/blob/main/"
DISCUSSION = "## The model in one page"
MISFIT = ("fit-free-h", "truth-h")  # must stand in the text before the discussion heading
TOKEN = re.compile(r"\{\{([^{}]*)\}\}")
Row = dict[str, Any]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def at_pointer(doc: Any, pointer: str) -> Any:
    """Follow a JSON pointer (RFC 6901)."""
    for raw in pointer.split("/")[1:]:
        key = raw.replace("~1", "/").replace("~0", "~")
        doc = doc[int(key)] if isinstance(doc, list) else doc[key]
    return doc


def printed_form(value: Any, row: Row) -> str:
    """The value as the note must print it: scaled, made positive if declared, rounded."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        return str(value)
    number = Decimal(repr(value)) * Decimal(str(row.get("scale", 1)))
    number = abs(number) if row.get("abs") else number
    return str(number.quantize(Decimal(1).scaleb(-row["round"]), ROUND_HALF_UP))


def stands_in(text: str, piece: str) -> int:
    """How often ``piece`` stands in ``text`` without being part of a longer number."""
    return len(re.findall(rf"(?<![0-9])(?<![0-9]\.){re.escape(piece)}(?!\.?[0-9])", text))


def check_approvals(root: Path, approvals: list[Row]) -> list[str]:
    """Each approval's ledger line must still stand, word for word, as an approval."""
    lines = {sha(x.encode()): x for x in (root / LEDGER).read_text("utf-8").splitlines()}
    errors = []
    for a in approvals:
        line = lines.get(a["ledger_sha256"])
        if line is None:
            errors.append(f"approval {a['id']}: its ledger line is gone or changed")
            continue
        status = line.split("|")[4].strip()
        if not status.startswith("APPROVED (author") or f'"{a["words"]}"' not in status:
            errors.append(f"approval {a['id']}: the ledger line says {status[:60]!r}")
    return errors


def covered(name: str, approval: Row) -> bool:
    inside = any(name == c or (c.endswith("/") and name.startswith(c)) for c in approval["covers"])
    return inside and name not in approval.get("excludes", [])


def check_value(row: Row, raw: bytes) -> str | None:
    """Compare one printed value with its result file; return the fault, if any."""
    text, printed = raw.decode("utf-8"), str(row["printed"])
    if row["file"].endswith(".json"):
        try:
            found = printed_form(at_pointer(json.loads(text), row["at"]), row)
        except (KeyError, IndexError, ValueError, TypeError) as err:
            return f"nothing usable at {row['at']} in {row['file']} ({err!r})"
        same = found.casefold() == printed.replace("−", "-").casefold()
        return None if same else f"the note prints {printed}, {row['file']} says {found}"
    times = text.splitlines().count(row["at"])
    if times != 1:
        return f"its line stands {times} times in {row['file']}"
    if not stands_in(row["at"], printed):
        return f"the note prints {printed}, which does not stand in its line of {row['file']}"
    return None


def check_claims(root: Path, data: Row) -> list[str]:
    errors = check_approvals(root, data["approvals"])
    approvals = {a["id"]: a for a in data["approvals"]}
    seen: set[str] = set()
    changed: dict[str, list[str]] = {}
    for row in data["claims"]:
        cid = row["id"]
        if cid in seen:
            errors.append(f"claim {cid}: the id stands twice")
        seen.add(cid)
        approval = approvals.get(row.get("approval", ""))
        if row.get("approved") != "yes" or approval is None:
            errors.append(f"claim {cid}: not approved")
        elif not covered(row["file"], approval):
            errors.append(f"claim {cid}: {row['file']} is not covered by approval {approval['id']}")
        path = root / row["file"]
        raw = path.read_bytes() if path.is_file() else b""
        if sha(raw) != row["sha256"]:
            changed.setdefault(row["file"], []).append(cid)
        elif fault := check_value(row, raw):
            errors.append(f"claim {cid}: {fault}")
    errors += [f"{f} changed or is gone; claims: {', '.join(ids)}" for f, ids in changed.items()]
    return errors


def figure_ids(fig: Row) -> set[str]:
    ids = {i for pair in fig["curve"] for i in pair} | set(fig["curve_error"])
    return ids | {fig["line"], fig["truth"]} | {f[k] for f in fig["fits"] for k in ("mean", "sd")}


def check_template(data: Row, template: str) -> list[str]:
    """Known ids, no unused claim, no undeclared digit, the misfit before the discussion."""
    errors, known = [], {c["id"] for c in data["claims"]}
    used = set(TOKEN.findall(template)) | figure_ids(data["figure"])
    errors += [f"unknown claim id {i}" for i in sorted(used - known)]
    errors += [f"claim {i} is used nowhere" for i in sorted(known - used)]
    bare = TOKEN.sub("", template)
    for lit in sorted(data["literals"], key=lambda x: -len(x["text"])):
        times, allowed = stands_in(bare, lit["text"]), lit.get("count", 1)
        if times != allowed:
            errors.append(f"literal {lit['text']!r} stands {times} times, declared {allowed}")
        bare = bare.replace(lit["text"], "")
    for n, line in enumerate(bare.split("\n"), 1):
        if digits := re.findall(r"[0-9][0-9.,]*", line):
            errors.append(f"NOTE.template.md:{n}: undeclared digits {', '.join(digits)}")
    labels = " ".join(f["label"] for f in data["figure"]["fits"])
    if re.search("[0-9]", labels):
        errors.append("a figure label holds a bare digit")
    before = template.split(DISCUSSION)[0] if DISCUSSION in template else ""
    for cid in MISFIT:
        if f"{{{{{cid}}}}}" not in before:
            errors.append(f"claim {cid} must stand before the heading {DISCUSSION!r}")
    return errors


def draw(data: Row) -> str:
    """The figure, drawn only from claims. Left: factor against prior width. Right: the fits."""
    text = {c["id"]: str(c["printed"]) for c in data["claims"]}
    val, fig = (
        {k: float(v) for k, v in text.items() if re.fullmatch(r"-?[\d.]+", v)},
        data["figure"],
    )
    out: list[str] = []
    halo = 'stroke="#fff" stroke-width="4" paint-order="stroke"'

    def put(x: float, y: float, s: str, anchor: str = "middle", extra: str = "") -> None:
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra} {halo}>{s}</text>')

    def line(x1: float, y1: float, x2: float, y2: float, style: str) -> None:
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>')

    axis, blue = 'stroke="#555"', 'stroke="#1f5fa8" stroke-width="2"'
    red = 'stroke="#b3361e" stroke-width="1.5" stroke-dasharray="6 4"'
    curve = [(val[x], val[y], text[x], text[y]) for x, y in fig["curve"]]
    top = max(y for _, y, _, _ in curve) * 1.12
    xs = [90 + 320 * i / (len(curve) - 1) for i in range(len(curve))]
    ys = [330 - 270 * y / top for _, y, _, _ in curve]
    put(250, 28, "Widening factor against the prior width", extra=' font-weight="bold"')
    line(60, 330, 440, 330, axis)
    line(60, 60, 60, 330, axis)
    limit = 330 - 270 * val[fig["line"]] / top
    line(60, limit, 440, limit, red)
    put(436, limit - 6, f"reviewer's line {text[fig['line']]}", "end", ' fill="#b3361e"')
    out.append(
        f'<polyline fill="none" {blue} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys, strict=True))}"/>'
    )
    centre, error = fig["curve_error"]
    for x, y, (_, _, width, factor), (_, cid) in zip(xs, ys, curve, fig["curve"], strict=True):
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#1f5fa8"/>')
        put(x, 350, width)
        label = factor
        if cid == centre:
            half = 270 * val[error] / top
            line(x, y - half, x, y + half, blue)
            label = f"{factor} ± {text[error]}"
        put(x - 9, y - 9, label, "end" if x > 120 else "middle")
    put(250, 374, "prior width on the rate evolution, κ (each step doubles)")
    truth, fits = val[fig["truth"]], fig["fits"]
    ends = [truth, *(val[f["mean"]] + s * val[f["sd"]] for f in fits for s in (-1, 1))]
    low, high = min(ends), max(ends)

    def across(value: float) -> float:
        return 520 + 340 * (value - low) / ((high - low) or 1)

    put(690, 28, "Where the fits land, h", extra=' font-weight="bold"')
    line(across(truth), 66, across(truth), 330, red)
    put(across(truth), 58, f"simulated truth {text[fig['truth']]}", extra=' fill="#b3361e"')
    for n, f in enumerate(fits):
        y, mean, sd = 110 + 220 * (n + 0.3) / len(fits), val[f["mean"]], val[f["sd"]]
        line(across(mean - sd), y, across(mean + sd), y, blue)
        out.append(f'<circle cx="{across(mean):.1f}" cy="{y:.1f}" r="5" fill="#1f5fa8"/>')
        left = across(mean) < 690
        put(520 if left else 860, y - 14, html.escape(f["label"]), "start" if left else "end")
        put(across(mean), y + 20, f"{text[f['mean']]} ± {text[f['sd']]}")
    line(520, 330, 860, 330, axis)
    put(690, 350, "h (Hubble constant in units of a hundred km/s/Mpc)")
    head = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 390" role="img" '
        'font-family="sans-serif" font-size="13" fill="#222">'
        "<title>The widening factor against the prior width, and where the fits land</title>"
        '<rect width="900" height="390" fill="#fff"/>'
    )
    return head + "\n" + "\n".join(out) + "\n</svg>\n"


def appendix(data: Row) -> str:
    """The claims table: where every number of the text and the figure comes from."""
    lines = ["", "## Appendix: every number and its file", ""]
    lines += ["The author's approvals, each a line of [the ledger](../../" + str(LEDGER) + "):", ""]
    label = {a["id"]: a.get("label", a["id"]) for a in data["approvals"]}
    for a in data["approvals"]:
        lines.append(
            f"- **{label[a['id']]}** ({a['time'][:10]}): “{a['words']}”. {a.get('about', '')}"
        )
    lines += [
        "",
        "| number | what it is | file and place | approval | caution |",
        "|---|---|---|---|---|",
    ]
    for c in data["claims"]:
        how = f", times {c['scale']}" if "scale" in c else ""
        how += ", without its sign" if c.get("abs") else ""
        place = c["at"].strip() if len(c["at"]) < 90 else c["at"].strip()[:80] + " …"
        place = place.replace("|", "\\|").replace("`", "")
        link = f"[{Path(c['file']).name}](../../{c['file']}) `{place}`{how}"
        cells = [f"{c['printed']}", c["sentence"], link, label[c["approval"]], c["caveat"]]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "The files, with the start of their sha256:", ""]
    files = {c["file"]: c["sha256"] for c in data["claims"]}
    lines += [f"- `{name}` {digest[:16]}" for name, digest in sorted(files.items())]
    return "\n".join(lines) + "\n"


def inline(text: str) -> str:
    """Markdown inside a line: code, bold, italic, links (made absolute)."""
    parts = re.split(r"(`[^`]*`)", html.escape(text, quote=False).replace("\\|", "&#124;"))
    for i, part in enumerate(parts):
        if part.startswith("`"):
            parts[i] = f"<code>{part[1:-1]}</code>"
            continue
        part = re.sub(r"\]\(\.\./\.\./", f"]({BLOB}", part)
        part = re.sub(r"\[([^\]]*)\]\(([^)]*)\)", r'<a href="\2">\1</a>', part)
        part = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", part)
        parts[i] = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"<i>\1</i>", part)
    return "".join(parts)


def to_html(note: str, figure: str) -> str:
    """One self-contained page: enough Markdown for this note, the figure inline."""
    body: list[str] = []
    for block in re.split(r"\n\s*\n", note.strip()):
        lines = block.split("\n")
        if block.startswith("```"):
            body.append("<pre>" + html.escape("\n".join(lines[1:-1])) + "</pre>")
        elif head := re.match(r"(#+) (.*)", block):
            body.append(f"<h{len(head[1])}>{inline(head[2])}</h{len(head[1])}>")
        elif block.startswith("!["):
            body.append(f"<figure>{figure}</figure>")
        elif block.startswith("|"):
            rows = [re.split(r"(?<!\\)\|", x)[1:-1] for x in lines if not x.startswith("|---")]
            cells = [[inline(c.strip()) for c in r] for r in rows]
            body.append("<table><tr>" + "".join(f"<th>{c}</th>" for c in cells[0]) + "</tr>")
            body += ["<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[1:]]
            body.append("</table>")
        elif block.startswith("- "):
            items = re.split(r"\n?^- ", block, flags=re.M)[1:]
            body.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        else:
            body.append(f"<p>{inline(block)}</p>")
    style = (
        "body{max-width:46rem;margin:2rem auto;padding:0 1rem;font:16px/1.5 Georgia,serif;"
        "color:#222;background:#fff}table{border-collapse:collapse;font-size:13px;display:block;"
        "overflow-x:auto}td,th{border:1px solid #ccc;padding:3px 6px;text-align:left;"
        "vertical-align:top}pre{font-size:12px;background:#f5f5f5;padding:.7rem;overflow-x:auto}"
        "code{font-size:85%;overflow-wrap:anywhere}svg{width:100%;height:auto}"
        "@page{margin:11mm 14mm}@media print{body{max-width:none;margin:0;padding:0;"
        "font:9.5pt/1.27 'Times New Roman','Liberation Serif',serif}h1{font-size:14pt;margin:0 0 4pt}"
        "h2{font-size:11pt;margin:6pt 0 2pt}p,ul,table,figure{margin:3pt 0}table{display:table;"
        "font-size:8pt}td,th{padding:1px 4px}h1,h2{break-after:avoid}figure,tr,pre{break-inside:avoid}pre{font-size:7.5pt;white-space:pre-wrap;margin:3pt 0}}"
    )
    title = html.escape(note.split("\n", 1)[0].lstrip("# "))
    return (
        f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<style>{style}</style></head><body>\n" + "\n".join(body) + "\n"
        f"<p><small>Made from NOTE.md, sha256 {sha(note.encode())}</small></p>\n</body></html>\n"
    )


def build(root: Path) -> tuple[dict[str, str], list[str]]:
    data = json.loads((root / NOTE / "claims.json").read_text("utf-8"))
    template = (root / NOTE / "NOTE.template.md").read_text("utf-8")
    errors = check_claims(root, data) + check_template(data, template)
    if errors:
        return {}, errors
    printed = {c["id"]: str(c["printed"]) for c in data["claims"]}
    note = TOKEN.sub(lambda m: printed[m[1]], template).rstrip() + "\n" + appendix(data)
    figure = draw(data)
    return {"NOTE.md": note, "figure.svg": figure, "NOTE.html": to_html(note, figure)}, []


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the note.")
    parser.add_argument("--check", action="store_true", help="write nothing, compare")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    outputs, errors = build(args.root)
    for name, text in outputs.items():
        path = args.root / NOTE / name
        if not args.check:
            path.write_text(text, "utf-8")
        elif not path.is_file() or path.read_bytes() != text.encode():
            errors.append(f"{name} differs from what the claims file builds; run build.py")
    for error in errors:
        print(f"REFUSED: {error}", file=sys.stderr)
    if not errors:
        print("the note agrees with its result files" if args.check else "the note is built")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

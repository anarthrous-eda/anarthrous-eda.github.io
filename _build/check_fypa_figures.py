"""Compare the numbers on the Verification pages with FYPA's own documents.

    python _build/check_fypa_figures.py <FYPA folder> [--list]

Every number in a case must appear in the section of the document that the case cites.
Every other number on the pages, and every charted value, must appear somewhere in FYPA's
validation documents or in DERIVED below, with the reason. --list prints page, number and
source line. This needs a copy of FYPA, so it is not part of test_docs.py.
"""

import re
import sys
import tomllib
from pathlib import Path

import verification

DOCS = [
    "docs/validation.md",
    "docs/user-guide/12-check-fypa-yourself.md",
    "ExampleDesigns/Sandbox/README.md",
    "ExampleDesigns/KiCad_CapMounting/README.md",
]
# Numbers that are arithmetic on, or rounding of, a documented number.
DERIVED = {
    "23.63": "23.6315 mV, rounded",
    "47.12": "47.1183 mV, rounded",
    "47.26": "47.2630 mV, rounded",
    "0.03556": "35.56 µm in mm",
    "0.6931": "ln 2",
    "3.1416": "pi",
    "7.2": "7.15 and 7.16 %, rounded up",
    "1.9": "1.87 %, rounded up",
    "0.4": "0.39 %, rounded up",
    "0.2 %": "0.13 %, rounded up",
    "161": "last line of FYPA.py validate at the cited revision",
    "70 times": "1 uA limit over 13.3 nA",
    "41 µA": "known limit 11",
}
NUMBER = re.compile(r"(?<![\w.])\d+(?:,\d{3})*(?:\.\d+)?(?:e-\d+)?")


def numbers(text: str) -> list[str]:
    text = re.sub(r"\]\([^)]*\)|https?://\S+", " ", text)
    return NUMBER.findall(text)


def anchor(heading: str) -> str:
    heading = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return heading.replace(" ", "-")


def section(lines: list[str], name: str) -> tuple[int, int]:
    """Line range of a heading's text, with the headings under it."""
    for i, line in enumerate(lines):
        match = re.match(r"(#+) (.*)", line)
        if match and anchor(match[2]) == name:
            depth = len(match[1])
            for j in range(i + 1, len(lines)):
                if re.match(rf"#{{1,{depth}}} ", lines[j]):
                    return i, j
            return i, len(lines)
    raise SystemExit(f"No heading #{name}")


def main() -> int:
    folder, show = Path(sys.argv[1]), "--list" in sys.argv
    docs = {name: (folder / name).read_text(encoding="utf-8").splitlines() for name in DOCS}
    figures = verification.load_figures(verification.SOURCE)
    figures["version"]["commit"] = "revision"  # not a figure, though it may look like one
    problems = 0

    def look(page: str, number: str, where: list[tuple[str, int, int]]) -> None:
        nonlocal problems
        for name, start, end in where:
            for i in range(start, end):
                if number in numbers(docs[name][i]):
                    if show:
                        print(f"{page}\t{number}\t{name}:{i + 1}")
                    return
        reason = next((v for k, v in DERIVED.items() if k.split()[0] == number), None)
        if reason:
            if show:
                print(f"{page}\t{number}\t{reason}")
            return
        problems += 1
        print(f"NOT FOUND\t{page}\t{number}")

    everywhere = [(name, 0, len(lines)) for name, lines in docs.items()]
    for path in sorted(verification.SOURCE.glob("*.md")):
        text = verification.substitute(path.read_text(encoding="utf-8"), figures)
        blocks = re.findall(r"```case\n(.*?)```", text, re.DOTALL)
        for block in blocks:
            data = tomllib.loads(block)
            name, _, heading = data["source"].partition("#")
            start, end = section(docs[name], heading)
            for row in data["rows"]:
                for number in numbers(" ".join(row[1:])):
                    look(f"{path.stem}: {data['title']}", number, [(name, start, end)])
        rest = re.sub(r"```case\n(.*?)```", "", text, flags=re.DOTALL)
        prose = [rest] + [
            " ".join(str(v) for k, v in tomllib.loads(b).items() if k not in ("rows", "source"))
            for b in blocks
        ]
        for number in dict.fromkeys(n for p in prose for n in numbers(p)):
            if "." in number or "," in number or len(number) > 2:
                look(path.stem, number, everywhere)
    charted = [
        ("via-weight", figures["via_weight"]["rows"], "one-via-in-true-3d"),
        ("via-array", figures["via_array"]["rows"], "copper-that-is-truly-three-dimensional-against-elmer"),
        ("cap-chart", figures["capacitor"]["known"], "inductance-against-fasthenry"),
        ("cap-chart", figures["capacitor"]["blind"], "inductance-against-fasthenry"),
    ]
    lines = docs["docs/validation.md"]
    for chart, rows, heading in charted:
        start, end = section(lines, heading)
        for row in rows:
            label = " ".join(v for k, v in row.items() if k in ("copper", "layout"))
            # The error and any absolute values must stand together on one line of the table.
            wanted = [row["error"] + " %", *(row[k] for k in ("fasthenry", "fypa") if k in row)]
            hit = next((i for i in range(start, end) if all(w in lines[i] for w in wanted)), None)
            if hit is None:
                problems += 1
                print(f"NOT FOUND\t{chart}\t{label}\t{wanted}")
            elif show:
                print(f"{chart}: {label}\t{row['error']}\tdocs/validation.md:{hit + 1}")
    print(f"{problems} numbers without a source")
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())

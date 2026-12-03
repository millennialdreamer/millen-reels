"""Compare the three language copies: same number of headings, table rows and code blocks.

Usage: python3 tools/check_docs.py    (exit code 1 if a copy differs)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETS = [("README.md", "README.zh.md", "README.ja.md"),
        ("CONVENTIONS.md", "docs/zh/CONVENTIONS.zh.md", "docs/ja/CONVENTIONS.ja.md"),
        ("examples/leap-second/README.md", "examples/leap-second/README.zh.md", "examples/leap-second/README.ja.md")]


def shape(path: Path) -> tuple:
    text = path.read_text("utf-8")
    code = len(re.findall(r"^```", text, flags=re.M)) // 2
    body = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    heads = tuple(len(m) for m in re.findall(r"^(#+) ", body, flags=re.M))
    rows = len(re.findall(r"^\|", body, flags=re.M))
    bullets = len(re.findall(r"^- ", body, flags=re.M))
    return heads, rows, code, bullets


bad = 0
for names in SETS:
    shapes = [shape(ROOT / n) for n in names]
    for name, s in zip(names[1:], shapes[1:]):
        if s != shapes[0]:
            bad += 1
            print(f"{name} differs from {names[0]}: headings {s[0]} vs {shapes[0][0]}, "
                  f"table rows {s[1]} vs {shapes[0][1]}, code blocks {s[2]} vs {shapes[0][2]}, bullets {s[3]} vs {shapes[0][3]}")
print("ok: the three languages have the same sections, tables, code blocks and lists" if not bad else f"{bad} file(s) differ")
sys.exit(1 if bad else 0)

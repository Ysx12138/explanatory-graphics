#!/usr/bin/env python3
"""Assemble and audit the 23-form Neo-Swiss Explanatory Graphics catalog."""

from __future__ import annotations

import argparse
import collections
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

CATEGORY_FILES = [
    (1, "cat-1-flow.html"),
    (2, "cat-2-time.html"),
    (3, "cat-3-compare.html"),
    (4, "cat-4-structure.html"),
    (5, "cat-5-scale.html"),
    (6, "cat-6-state.html"),
]


def assemble(skill_root: pathlib.Path, check_only: bool) -> int:
    templates_dir = skill_root / "templates"
    index_path = templates_dir / "index.html"
    cat_dir = templates_dir / "categories"

    if not index_path.exists():
        print(f"ERROR: missing {index_path}", file=sys.stderr)
        return 1

    html = index_path.read_text(encoding="utf-8")

    for idx, fname in CATEGORY_FILES:
        frag_path = cat_dir / fname
        if not frag_path.exists():
            print(f"ERROR: missing {frag_path}", file=sys.stderr)
            return 1
        frag = frag_path.read_text(encoding="utf-8").strip()
        if f'id="cat-{idx}"' not in frag:
            print(f"ERROR: {fname} missing id=\"cat-{idx}\"", file=sys.stderr)
            return 1

        next_boundary = (
            rf'<section\s+class="cat-section"\s+id="cat-{idx + 1}">'
            if idx < 6
            else r"<footer\b"
        )
        pattern = re.compile(
            rf'<section\s+class="cat-section"\s+id="cat-{idx}">.*?</section>(?=\s*{next_boundary})',
            re.S,
        )
        match = pattern.search(html)
        if not match:
            print(f"ERROR: could not find section cat-{idx} in index.html", file=sys.stderr)
            return 1
        if not check_only:
            html = html[: match.start()] + frag + html[match.end() :]

    if not check_only:
        index_path.write_text(html, encoding="utf-8")

    plates = len(re.findall(r'<article\b[^>]*class="[^"]*\bplate\b', html))
    ids = re.findall(r'\bid="([^"]+)"', html)
    dup_ids = [k for k, v in collections.Counter(ids).items() if v > 1]
    scripts = re.findall(r"<script\b[^>]*>(.*?)</script>", html, re.S)

    print(f"index_bytes={len(html.encode('utf-8'))}")
    print(f"plate_count={plates}")
    print(f"duplicate_ids={dup_ids}")
    print(f"script_blocks={len(scripts)}")

    if plates != 23 or dup_ids:
        print("ERROR: expected 23 plates and 0 duplicate IDs", file=sys.stderr)
        return 1

    node_bin = shutil.which("node")
    if node_bin:
        for i, script in enumerate(scripts, 1):
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tf:
                tf.write(script)
                temp_path = pathlib.Path(tf.name)
            try:
                proc = subprocess.run(
                    [node_bin, "--check", str(temp_path)],
                    capture_output=True,
                    text=True,
                )
            finally:
                temp_path.unlink(missing_ok=True)
            if proc.returncode != 0:
                print(f"ERROR: script block #{i} failed syntax check:\n{proc.stderr}", file=sys.stderr)
                return 1
        print("node_check=PASS")
    else:
        print("node_check=SKIPPED (node not found)")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate index.html and categories without modifying files.",
    )
    args = parser.parse_args()
    skill_root = pathlib.Path(__file__).resolve().parent.parent
    return assemble(skill_root, check_only=args.check_only)


if __name__ == "__main__":
    raise SystemExit(main())

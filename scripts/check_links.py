#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Link check for the rendered site — the local equivalent of htmltest in CI.

Checks every internal `href`/`src` in every page under the given root:
relative links resolve against the page's own directory; absolute links
(`/AcaDocs/Calculus/...`) resolve against the site prefix derived from each
course folder's own canonical URL, so `%20` in `Linear%20Algebra` maps back to
the `Linear Algebra/` folder on disk.

Exits 1 on any broken internal link.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKIP_PARTS = {"assets", "search"}
SKIP_SCHEMES = ("http://", "https://", "mailto:", "javascript:", "data:", "//")
CANON = re.compile(r'<link rel="canonical" href="([^"]+)"')
LINK = re.compile(r'(?:href|src)="([^"#?]+)')


def course_prefixes(root: Path) -> dict[str, str]:
    """Map each top-level course folder to its decoded URL prefix."""
    out: dict[str, str] = {}
    for d in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in SKIP_PARTS):
        index = d / "index.html"
        if not index.is_file():
            continue
        m = CANON.search(index.read_text(encoding="utf-8", errors="ignore"))
        if not m:
            continue
        path = unquote(urlsplit(m.group(1)).path)
        out[d.name] = path if path.endswith("/") else path + "/"
    return out


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist").resolve()
    prefixes = course_prefixes(root)
    pages = links = bad = 0
    samples: list[tuple[str, str]] = []

    def fail(page: Path, url: str) -> None:
        nonlocal bad
        bad += 1
        if len(samples) < 10:
            samples.append((str(page.relative_to(root)), url))

    for page in sorted(root.rglob("*.html")):
        if SKIP_PARTS & set(page.parts):
            continue
        pages += 1
        text = page.read_text(encoding="utf-8", errors="ignore")
        rel_parts = page.relative_to(root).parts
        prefix = prefixes.get(rel_parts[0], "/")

        for m in LINK.finditer(text):
            u = m.group(1)
            if u.startswith(SKIP_SCHEMES):
                continue
            links += 1
            p = unquote(u.split("?")[0])
            if p.startswith("/"):
                if prefix == "/":
                    target = (root / p.lstrip("/")).resolve()
                elif p.startswith(prefix):
                    target = (root / rel_parts[0] / p[len(prefix):]).resolve()
                elif p in (prefix.rstrip("/"), prefix):
                    target = (root / rel_parts[0]).resolve()
                else:
                    fail(page, u)
                    continue
            else:
                target = (page.parent / p).resolve()
            if p.endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.exists():
                fail(page, u)

    print(f"pages={pages} links={links} broken={bad}")
    for s in samples:
        print("  BROKEN", s)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the AcaDocs knowledge sites with MkDocs — OI-wiki style.

Source of truth
---------------
`<course>/docs/**/*.md` and `<course>/docs_en/**/*.md` are *hand-written*. Nothing in
this repository generates or overwrites them. `mkdocs.yml` / `mkdocs_en.yml` carry the
nav by hand. This script only *renders*:

    mkdocs build (zh) -> dist/<course>/      mkdocs build (en) -> dist/<course>/en/
                                                     ->  legacy page.html redirect stubs
                                                     ->  dist/index.html + favicon + launchers

Never touch md files here. If a page needs a change, edit the md.

Usage:  python3 scripts/build.py [--clean]
        SITE_DIR / DIST_DIR env vars override the defaults.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = Path(os.environ.get("DIST_DIR", ROOT / "dist"))

# (course folder under dist, mkdocs config, extra legacy stub roots)
COURSES = [
    ("Calculus", "calculus"),
    ("Linear Algebra", "linear-algebra"),
]


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print(">>", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def legacy_stubs(site: Path) -> int:
    """Old flat `page.html` URLs stay alive: emit `page.html` -> `page/` redirect.

    Skips the site root, asset/search trees, and section index pages (whose old
    form `dir/index.html` still resolves to the built `dir/index.html`).
    """
    n = 0
    for idx in sorted(site.rglob("index.html")):
        rel = idx.parent.relative_to(site)
        if not rel.parts:
            continue
        if any(p in ("assets", "search") for p in rel.parts):
            continue
        if rel.parts[0] == "en":
            continue  # the English tree is stubbed by its own legacy_stubs() call
        if rel.parts[0] == "en":
            continue  # the English tree is stubbed by its own legacy_stubs() call
        if any((d / "index.html").is_file() for d in idx.parent.iterdir() if d.is_dir()):
            continue
        stub = site / (str(rel) + ".html")
        dn = rel.name + "/"
        stub.write_text(
            '<!doctype html><html><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0; url={dn}">'
            f'<link rel="canonical" href="{dn}"><title>Redirect</title></head>'
            f'<body><a href="{dn}">Continue</a></body></html>',
            encoding="utf-8",
        )
        n += 1
    return n


def build_course(name: str, src: str) -> tuple[int, int]:
    """Render one course: zh into dist/<name>, en into dist/<name>/en."""
    course_dir = ROOT / src
    zh_cfg = course_dir / "mkdocs.yml"
    en_cfg = course_dir / "mkdocs_en.yml"
    site_zh = DIST / name
    site_en = site_zh / "en"

    for cfg, out in ((zh_cfg, site_zh), (en_cfg, site_en)):
        if not cfg.is_file():
            raise SystemExit(f"missing config: {cfg}")
        if out.exists():
            shutil.rmtree(out)
        run([sys.executable, "-m", "mkdocs", "build", "--clean", "-f", str(cfg)], cwd=course_dir)

    # English is already rendered directly into <course>/en/ by its own config.

    zh_n = legacy_stubs(site_zh)
    en_n = legacy_stubs(site_zh / "en")
    return zh_n, en_n


def build_root_index() -> None:
    """Copy the shared Website index page, favicon and per-course launchers into dist/.

    The index page is a plain static page: it lists every course folder found in
    dist/ and links to it in directory form (`<course>/`, never `<course>/index.html`).
    """
    assets = ROOT / "index"
    for f in sorted(assets.iterdir()):
        if f.is_file():
            shutil.copy2(f, DIST / f.name)
    for name, src in COURSES:
        launchers = ROOT / src / "launchers"
        if not launchers.is_dir():
            continue
        for f in sorted(launchers.iterdir()):
            if not f.is_file():
                continue
            dst = DIST / name / f.name
            shutil.copy2(f, dst)
            if f.name.endswith(".command"):
                os.chmod(dst, 0o755)


def main() -> None:
    ap = argparse.ArgumentParser(description="Render all course sites with MkDocs.")
    ap.add_argument("--clean", action="store_true", help="wipe dist/ first")
    args = ap.parse_args()

    if args.clean and DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True, exist_ok=True)

    for name, src in COURSES:
        zh_n, en_n = build_course(name, src)
        print(f"{name}: legacy .html redirects {zh_n} zh / {en_n} en", flush=True)

    build_root_index()
    print("dist:", DIST, flush=True)


if __name__ == "__main__":
    main()

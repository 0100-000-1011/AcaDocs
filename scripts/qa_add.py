#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append a Q&A entry to hand-written Markdown pages.

Q&A pages (`<theme>/qa-<theme>.md`) are ordinary Markdown sources like every other
page. This helper only ever *appends* a new `## Qn. ...` section to the end of the
Chinese and English page — it never rewrites existing entries and never regenerates
the page from a database. The page stays readable and editable by hand.

Usage:
  python3 scripts/qa_add.py --theme limits --id my-slug --date 2026-12-21 \
      --question "..." --answer "..." --page limits/important-limit \
      [--question-en "..." --answer-en "..."]

  --answer / --answer-en may also be given as a file with --answer-file /
  --answer-en-file.

If the English text is omitted the Chinese text is reused (so the entry exists in
both languages; translate it later by editing docs_en/<theme>/qa-<theme>.md).
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZH_DOCS = ROOT / "calculus" / "docs"
EN_DOCS = ROOT / "calculus" / "docs_en"
SLUG = re.compile(r"^## Q(\d+)\.")


def last_qn(text: str) -> int:
    n = 0
    for line in text.split("\n"):
        m = SLUG.match(line)
        if m:
            n = max(n, int(m.group(1)))
    return n


def page_title(docs: Path, target: str, lang: str) -> str:
    """Title of the linked knowledge page (first `# ` heading), else its slug."""
    md = docs / (target + ".md")
    if md.is_file():
        for line in md.read_text(encoding="utf-8").split("\n"):
            if line.startswith("# "):
                return line[2:].strip()
    return target.split("/")[-1]


def append_entry(page: Path, docs: Path, *, qid: str, date: str, question: str,
                 answer: str, target: str, lang: str) -> int:
    text = page.read_text(encoding="utf-8")
    if f'<a id="qa-{qid}"></a>' in text:
        raise SystemExit(f"error: entry {qid} already exists in {page}")
    n = last_qn(text) + 1
    title = page_title(docs, target, lang)
    slug = target.split("/")[-1]
    if lang == "zh":
        related = f"> 相关知识点：[{title}]({slug}.md) · 提问日期 {date}"
    else:
        related = f"> Related page: [{title}]({slug}.md) · Asked {date}"
    block = (
        f"\n<a id=\"qa-{qid}\"></a>\n\n"
        f"## Q{n}. {question}\n\n"
        f"{answer.strip()}\n\n"
        f"{related}\n"
    )
    if not text.endswith("\n"):
        text += "\n"
    page.write_text(text.rstrip("\n") + "\n" + block, encoding="utf-8")
    return n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--theme", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--question", required=True)
    ap.add_argument("--answer", required=True)
    ap.add_argument("--question-en")
    ap.add_argument("--answer-en")
    ap.add_argument("--page", required=True, help="theme/page (no .md)")
    a = ap.parse_args()

    zh_page = ZH_DOCS / a.theme / f"qa-{a.theme}.md"
    en_page = EN_DOCS / a.theme / f"qa-{a.theme}.md"
    if not zh_page.is_file():
        raise SystemExit(f"error: missing {zh_page}")
    if not en_page.is_file():
        raise SystemExit(f"error: missing {en_page}")

    n = append_entry(zh_page, ZH_DOCS, qid=a.id, date=a.date,
                     question=a.question, answer=a.answer, target=a.page, lang="zh")
    append_entry(en_page, EN_DOCS, qid=a.id, date=a.date,
                 question=a.question_en or a.question,
                 answer=a.answer_en or a.answer, target=a.page, lang="en")
    print(f"{a.theme}/qa-{a.theme}.md <- Q{n} ({a.id})")
    print("rebuild with: python3 scripts/build.py")


if __name__ == "__main__":
    main()

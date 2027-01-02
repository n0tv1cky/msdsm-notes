#!/usr/bin/env python3
"""The generated Term 2 course list in index.html (the public home page).

render(html, files) rewrites only what sits between the <!-- courses:term2 -->
markers: one row per course that has a published note, and a recap link if the
course has a recap page. The rest of the page is hand-written and never touched.
publish.py calls this, so a course's first weekly note also puts it on the page.

Usage: python3 scripts/home_page.py     # rewrite the list from the notes in git
"""
import re
import subprocess
from html import escape
from pathlib import Path

import generate_notes as gen

REPO = Path(__file__).resolve().parent.parent
PAGE = "index.html"
TREE = "https://github.com/n0tv1cky/msdsm-notes/tree/main"
BLOCK_RE = re.compile(r"(<!-- courses:term2 -->\n).*?([ ]*<!-- /courses:term2 -->)", re.S)
COURSE_RE = re.compile(r"(term2/dsm(\d{3})-[a-z0-9-]+)/lectures/DSM-[^/]+\.md")
WORDS = "zero one two three four five six seven eight nine ten".split()


def outside(html):
    """The hand-written part of the page. ValueError unless there is exactly one list."""
    if len(BLOCK_RE.findall(html)) != 1:
        raise ValueError("index.html has no single courses:term2 block")
    return BLOCK_RE.sub(r"\1\2", html)


def row(code, folder, recap):
    name = gen.COURSE_GUIDANCE[code][0]                      # "DSM-201 (Marketing Management)"
    title = escape(re.fullmatch(r"DSM-\d+ \((.*)\)", name).group(1))
    pill = (f'          <a class="pill recap" href="{folder}/recap/course-recap.html">Interactive recap</a>\n'
            if recap else "")
    return f'''      <div class="course-row">
        <div class="course-info">
          <span class="course-code">DSM-{code}</span>
          <span class="course-title">{title}</span>
        </div>
        <div class="course-links">
{pill}          <a class="pill lectures" href="{TREE}/{folder}/lectures">Lecture notes</a>
        </div>
      </div>
'''


def render(html, files):
    """`html` with its course list rebuilt from `files`, the repo paths that are public."""
    outside(html)
    files = set(files)
    courses = sorted({(m[2], m[1]) for m in map(COURSE_RE.fullmatch, files) if m})
    n = len(courses)
    block = (f'''    <summary class="term-head">
      <h2>Term 2</h2>
      <span>term2/ — {WORDS[n] if n < len(WORDS) else n} course{"" if n == 1 else "s"} so far</span>
    </summary>
    <div class="course-list">

''' + "\n".join(row(c, f, f"{f}/recap/course-recap.html" in files) for c, f in courses)
             + "\n    </div>\n")
    return BLOCK_RE.sub(lambda m: m[1] + block + m[2], html)


if __name__ == "__main__":
    page = REPO / PAGE
    tracked = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True).stdout
    old = page.read_text(encoding="utf-8")
    new = render(old, tracked.splitlines())
    if new != old:
        page.write_text(new, encoding="utf-8")
    print("index.html updated" if new != old else "index.html already up to date")

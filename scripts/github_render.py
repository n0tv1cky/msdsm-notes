#!/usr/bin/env python3
"""Does a note look right on github.com? Asks GitHub itself, in headless Chrome.

github_math.py checks the source against rules; this looks at the result, after GitHub's
own markdown and maths code has run: formulas that show an error or never render, unknown
LaTeX commands, tables left as text, and raw LaTeX or markdown showing on the page.

text_issues({name: text})  an unpublished note: GitHub's markdown API makes the HTML, which
                           is swapped into a github.com page open in our own browser, so
                           nothing is published. The text does go to GitHub, so call it only
                           after the privacy checks.
live_issues([path])        notes already on GitHub, at their real pages.

Both return {name: [problem, ...]}; a note that could not be checked has None.

Usage: /usr/bin/python3 scripts/github_render.py NOTE.md ...     unpublished files
       /usr/bin/python3 scripts/github_render.py --live [PATH ...]   default: every note
"""
import asyncio
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BLOB = "https://github.com/n0tv1cky/msdsm-notes/blob/main/"
TABS = 6

LOOK = r"""async () => {
  const art = document.querySelector('article.markdown-body');
  const maths = [...art.querySelectorAll('math-renderer')];
  const settled = m => m.querySelector('math, mjx-container, .flash-error');
  for (let i = 0; i < 100 && !maths.every(settled); i++) await new Promise(r => setTimeout(r, 200));
  const out = [], cut = s => s.replace(/\s+/g, ' ').trim().slice(0, 120);
  for (const m of maths) {
    const err = m.querySelector('.flash-error');
    if (err) out.push(`formula error: ${cut(err.textContent)}: ${cut(m.querySelector('pre')?.textContent ?? '')}`);
    else if (!settled(m)) out.push(`formula did not render: ${cut(m.textContent)}`);
    else if (m.querySelector('merror, mjx-merror')) out.push(`formula error: ${cut(m.textContent)}`);
    else for (const t of m.querySelectorAll('mtext')) if (/^\\[a-zA-Z]/.test(t.textContent.trim())) out.push(`unknown LaTeX command: ${cut(t.textContent)}`);
  }
  const copy = art.cloneNode(true);
  copy.querySelectorAll('math-renderer, pre, code').forEach(e => e.replaceWith(' \u25A1 '));
  for (const b of copy.querySelectorAll('p, li, td, th, h1, h2, h3, h4, h5, h6')) {
    if (b.querySelector('p, li')) continue;
    const t = b.innerText ?? b.textContent;
    if (/^\s*\|.*\|\s*$/m.test(t)) out.push(`table shown as text: ${cut(t)}`);
    else if (/\\(frac|sum|int|sqrt|text|mathbf|mathrm|mathbb|begin|left|right|times|cdot|le|ge|alpha|beta|lambda|theta|sigma|mu)\b/.test(t) || /\$\s*\u25A1\s*\$|\$\$/.test(t)) out.push(`raw LaTeX showing: ${cut(t)}`);
    else if (/\*\*|^#{1,6} |```/m.test(t)) out.push(`raw markdown showing: ${cut(t)}`);
  }
  return {maths: maths.length, out: [...new Set(out)]};
}"""


def to_html(text):
    body = json.dumps({"text": text, "mode": "gfm", "context": "n0tv1cky/msdsm-notes"}).encode()
    req = urllib.request.Request("https://api.github.com/markdown", data=body, headers={
        "Content-Type": "application/json", "Accept": "application/vnd.github+json", "User-Agent": "notes-render-check"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


async def _run(jobs):
    """jobs: {name: (url, html or None)}"""
    from playwright.async_api import async_playwright
    results, gate = {}, asyncio.Semaphore(TABS)
    async with async_playwright() as p:
        chrome = await p.chromium.launch(channel="chrome", headless=True)

        async def one(name, url, html):
            async with gate:
                results[name] = None
                for attempt in range(3):
                    page = await chrome.new_page()
                    try:
                        r = await page.goto(url, wait_until="domcontentloaded", timeout=45000)
                        if r.status != 200:
                            raise RuntimeError(f"page answered {r.status}")
                        await page.wait_for_selector("article.markdown-body", timeout=30000)
                        if html is not None:
                            await page.evaluate("h => { document.querySelector('article.markdown-body').innerHTML = h }", html)
                        out = (await page.evaluate(LOOK))["out"]
                        if attempt < 2 and any(o.startswith("formula did not render") for o in out):
                            raise RuntimeError("some formulas were still loading")  # slow page, or really broken: look again
                        results[name] = out
                        return
                    except Exception as e:
                        print(f"render check, try {attempt + 1}: {name}: {str(e).splitlines()[0][:120]}", file=sys.stderr)
                        await asyncio.sleep(5 * (attempt + 1))
                    finally:
                        await page.close()
        await asyncio.gather(*(one(n, u, h) for n, (u, h) in jobs.items()))
        await chrome.close()
    return results


def _check(jobs):
    try:
        return asyncio.run(_run(jobs)) if jobs else {}
    except Exception as e:  # no browser: not the note's fault
        print(f"render check did not run: {type(e).__name__}", file=sys.stderr)
        return dict.fromkeys(jobs)


def text_issues(texts):
    jobs, out = {}, {}
    for name, text in texts.items():
        try:
            jobs[name] = (BLOB + "README.md", to_html(text))
        except OSError as e:
            print(f"render check: {name}: {e}", file=sys.stderr)
            out[name] = None
    return {**out, **_check(jobs)}


def live_issues(paths, commit="main"):
    """Pass the commit just pushed: GitHub may show the old page under main for a moment."""
    return _check({p: (BLOB.replace("/main/", f"/{commit}/") + p, None) for p in paths})


def main(argv):
    if argv[:1] == ["--live"]:
        paths = argv[1:] or [f for f in subprocess.run(["git", "ls-files", "*/lectures/*.md"], cwd=REPO, capture_output=True,
                                                       text=True, check=True).stdout.split("\n") if f]
        res = live_issues(paths)
    else:
        res = text_issues({a: Path(a).read_text(encoding="utf-8") for a in argv})
    for name, issues in sorted(res.items()):
        if issues is None:
            print(f"{name}: NOT CHECKED")
        for i in issues or []:
            print(f"{name}: {i}")
    bad = sum(1 for i in res.values() if i or i is None)
    print(f"{len(res)} note(s) checked, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

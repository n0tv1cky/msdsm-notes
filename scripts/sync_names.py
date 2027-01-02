#!/usr/bin/env python3
"""Check (and with --fix, apply) canonical names and front matter for lecture
notes and their transcripts, from the session list in sessions.json (see
sessions.py).

Run after any Drive rename. Notes (<TERM>/<course>/lectures/<name>.md) and
the private transcript pair (subjects/<course>/transcripts/<name>.txt/.vtt)
are renamed together; otherwise generate_notes.py would regenerate every
renamed lecture under its old name. Each note's leading front-matter block
(course, date, start, session, faculty) is rewritten to match.

After a renumbering, pass the sessions.json from before it with --from. Files
are then matched to their recording by Drive file ID. Without it, two classes
on one date can be mixed up: on 2026-12-21, DSM-201 sessions 8 and 9 became 7
and 8, so the old "8" looked correct already while being the wrong lecture.
With --from, the session number in each note's heading lines and the weekly
job's state (~/.msdsm-notes/state.json) follow the rename too.

Usage: python3 scripts/sync_names.py [--from OLD_SESSIONS_JSON] [--fix]
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from nav_links import update_all as update_nav
from sessions import FRONT_RE, load, lookup, name_of, with_front_matter

REPO = Path(__file__).resolve().parent.parent
SUBJECTS = Path("/Users/n0tv1cky/Documents/Personal/masters/subjects")
WEEKLY_STATE = Path.home() / ".msdsm-notes" / "state.json"


def tracked(path):
    return subprocess.run(["git", "ls-files", "--error-unmatch", str(path)],
                          cwd=REPO, capture_output=True).returncode == 0


def move(src, dst):
    if tracked(src):
        subprocess.run(["git", "mv", str(src), str(dst)], cwd=REPO, check=True)
    else:
        src.rename(dst)


def renames_from(old_file, sessions):
    """{old stem: (old entry, current entry)}, matched by Drive file ID."""
    now = {e["driveFileId"]: e for es in sessions.values() for e in es if e.get("driveFileId")}
    return {name_of(o): (o, now[o["driveFileId"]])
            for o in json.loads(Path(old_file).read_text())["sessions"] if o.get("driveFileId") in now}


def relabel(text, old, new):
    """Put the new session number in the lines between the navigation and the first section."""
    if old["session"] == new["session"]:
        return text
    code = old["course"].replace(" ", "-")
    a, b = old["session"], new["session"]
    start = FRONT_RE.match(text).end() if FRONT_RE.match(text) else 0
    end = text.find("\n## ", start)
    head = text[start:end if end > 0 else None]
    lines = head.split("\n")
    num = re.escape(a).replace(r"\-", "[-\u2013]")
    for i, line in enumerate(lines):
        if "](DSM-" in line:  # navigation: nav_links.py rewrites it
            continue
        line = re.sub(rf"{code}-{num}(?![\d-]*\d)|{code}-{num}(?=_)", f"{code}-{b}", line)
        lines[i] = re.sub(rf"(Sessions? ){num}(?!\d)",
                          lambda m: m.group(1) + (b.replace("-", "\u2013") if "\u2013" in m.group(0) else b), line)
    return text[:start] + "\n".join(lines) + (text[end:] if end > 0 else "")


def plan(sessions, known=None):
    known = known or {}
    moves, fronts, problems = [], [], []
    for course_dir in sorted(REPO.glob("term*/dsm*")):
        code = course_dir.name[3:6]
        notes = list((course_dir / "lectures").glob("*.md"))
        tdir = SUBJECTS / course_dir.name / "transcripts"
        trans = list(tdir.glob("*.txt")) + list(tdir.glob("*.vtt")) if tdir.is_dir() else []
        for f in notes + trans:
            old, entry = known.get(f.stem, (None, None))
            if entry is None:
                entry, why = lookup(code, f.stem, sessions)
            if entry is None:
                problems.append(f"{course_dir.name}/{f.name}: {why}")
                continue
            dst = f.with_name(name_of(entry) + f.suffix)
            if dst != f:
                moves.append((f, dst))
            if f.suffix == ".md":
                text = f.read_text(encoding="utf-8")
                if with_front_matter(text, entry) != text:
                    fronts.append((dst, entry, old))
    targets = [d for _, d in moves]
    for d in set(targets):
        if targets.count(d) > 1:
            problems.append(f"two files would be renamed to {d.name}")
    sources = {s for s, _ in moves}
    for _, d in moves:
        if d.exists() and d not in sources:
            problems.append(f"{d.name} already exists and is not itself being renamed")
    return moves, fronts, problems


def main():
    fix = "--fix" in sys.argv
    sessions = load()
    known, applied = {}, None
    if "--from" in sys.argv:
        old_file = sys.argv[sys.argv.index("--from") + 1]
        applied = Path(old_file + ".applied")
        if applied.exists():
            sys.exit(f"{old_file} was already applied; a second pass would shift the numbers again.")
        known = renames_from(old_file, sessions)
    moves, fronts, problems = plan(sessions, known)
    verb = "RENAME" if fix else "WOULD RENAME"
    for s, d in sorted(moves):
        print(f"{verb}: {s.parent.parent.name}/{s.parent.name}/{s.name} -> {d.name}")
    for d, *_ in fronts:
        print(f"{'UPDATE' if fix else 'WOULD UPDATE'} front matter: {d.name}")
    for p in problems:
        print("PROBLEM:", p)
    if not fix:
        print(f"\n{len(moves)} rename(s), {len(fronts)} front-matter update(s), "
              f"{len(problems)} problem(s). Re-run with --fix to apply.")
        return
    if any("would be renamed" in p or "already exists" in p or "has no -a/-b" in p for p in problems):
        sys.exit("Refusing to rename: unclear names above. After a renumbering, use --from.")
    if applied:
        applied.touch()
    # Two phases so chained renames (10->9, 11->10, 10->11) can't clobber each other.
    tmp = [(s, s.with_name(s.name + ".renaming"), d) for s, d in moves]
    for s, t, _ in tmp:
        move(s, t)
    for _, t, d in tmp:
        move(t, d)
    for d, entry, old in fronts:
        text = d.read_text(encoding="utf-8")
        if old:
            text = relabel(text, old, entry)
        d.write_text(with_front_matter(text, entry), encoding="utf-8")
    if known and WEEKLY_STATE.exists():
        state = json.loads(WEEKLY_STATE.read_text())
        state["lectures"] = {name_of(known[k][1]) if k in known else k: v for k, v in state["lectures"].items()}
        WEEKLY_STATE.write_text(json.dumps(state, indent=1))
    print(f"\nRenamed {len(moves)} file(s), updated front matter on {len(fronts)} note(s).")
    # Renames and new labels change the previous/next links.
    update_nav()


if __name__ == "__main__":
    main()

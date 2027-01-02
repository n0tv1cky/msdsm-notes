#!/usr/bin/env python3
"""Generate AI study notes from lecture transcripts using the Anthropic API
key from masters/.env (see the anthropic-api-key-location / drive-asr-transcripts
memories). Single shared script, course-specific guidance keyed by DSM code,
so new lectures/courses only need a dict entry, not a new script.

Lives in this repo (projects/msdsm-notes, standalone git repo, remote
github.com/n0tv1cky/msdsm-notes) and writes ITS OWN output here --
<this-repo>/<TERM>/<course-dir-name>/lectures/<name>.md -- not back into
subjects/. Raw transcripts stay private under subjects/<course>/transcripts/
(gitignored, not redistributable); only the derived notes this script
produces are published in this repo.

<TERM> comes from the course code: DSM 1xx -> term1, DSM 2xx -> term2 (see
sessions.term_of).

Usage: python3 scripts/generate_notes.py <transcripts_dir> [file1.txt file2.txt ...]
  <transcripts_dir> is still subjects/<dsm-code>-<short-title>/transcripts
  (files default to every *.txt in that dir; already-generated .md files
   in this repo's <TERM>/<course-dir-name>/lectures/ are skipped)

Session numbers come from ~/.zoom-recordings-sync/sessions.json (see
sessions.py): a transcript whose name doesn't match its canonical session
name is skipped, not generated under a stale number. Run scripts/sync_names.py --fix
first after any Drive rename.
"""
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from nav_links import update_lectures_dir
from github_math import github_issues, to_github
from notion_body import check as check_math
from sessions import load as load_sessions, lookup, name_of, term_of, with_front_matter

ENV_PATH = Path("/Users/n0tv1cky/Documents/Personal/masters/.env")
NOTES_REPO_DIR = Path(__file__).resolve().parent.parent
MODEL = "claude-opus-5-5"
MAX_TOKENS = 32000

COURSE_GUIDANCE = {
    "101": (
        "DSM-101 (Probability & Statistics)",
        "Capture named theorems/distributions precisely (e.g. CLT, Bayes' "
        "theorem, Gaussian/Poisson/Binomial), formulas written out exactly "
        "(e.g. standard error = sigma/sqrt(n)), and worked numerical "
        "examples with their actual numbers.",
    ),
    "102": (
        "DSM-102 (Programming Fundamentals for Data Science, likely Python)",
        "This content is code-heavy. Speech-to-text mangles programming "
        "syntax badly -- reconstruct it correctly using context (e.g. "
        "'four loop' -> for loop, 'dot append' -> .append(), 'i plus plus' "
        "-> i++, 'equals equals' -> ==, variable/function names as spoken). "
        "When the instructor writes or traces through code live, reproduce "
        "it as an actual fenced code block (best-effort reconstruction from "
        "the spoken walkthrough -- explicitly note where you had to infer "
        "exact syntax/values rather than presenting a guess as certain). "
        "List every function, keyword, operator, or built-in introduced "
        "with a one-line explanation. Call out any syntax rules, common "
        "mistakes, or debugging tips mentioned.",
    ),
    "103": (
        "DSM-103 (Data Structures)",
        "Correct ASR errors on CS terminology (e.g. 'big O', 'array', "
        "'pointer', 'recursion', 'stack', 'queue', 'linked list', "
        "'traversal'). For each algorithm discussed, give its steps/logic "
        "(as pseudocode or numbered steps) and time/space complexity if "
        "mentioned. Describe any diagrams or visual structures (trees, "
        "pointer diagrams, 2D array memory layouts) in words, since the "
        "transcript has no visuals. Call out indexing/addressing formulas "
        "explicitly (e.g. row-major vs column-major addressing) with the "
        "exact formula given.",
    ),
    "104": (
        "DSM-104 (Managerial Communication)",
        "Capture any communication frameworks, models, or rubrics "
        "discussed (e.g. audience-analysis dimensions, structuring a "
        "pitch, dos/don'ts of a presentation). Note any case examples, "
        "videos, or in-class exercises referenced and the lesson drawn "
        "from each -- summarize their content rather than quoting at "
        "length. Include any presentation/assignment guidelines or "
        "evaluation criteria mentioned.",
    ),
    "106": (
        "DSM-106 (Business Research)",
        "Sessions often work through a real company case study to teach "
        "a research/analytical framework. Capture the case's concrete "
        "details relevant to the analysis (company, product, numbers/"
        "prices/data used), the research question being addressed, and "
        "the methodology or framework applied (e.g. segmentation, "
        "regression, hypothesis testing, survey design, sampling). "
        "Include any statistical formulas, terms (validity, reliability, "
        "significance), or analytical steps explicitly mentioned, with "
        "the actual numbers used in any worked example.",
    ),
    "107": (
        "DSM-107 (Managerial Economics)",
        "Capture named economic models/curves (e.g. isocost, isoquant, "
        "demand/supply, MRS, MRT, opportunity cost, comparative "
        "advantage), any graphs described verbally (describe the axes "
        "and the shape/movement of the curve), and worked numerical "
        "examples with their actual numbers.",
    ),
    "108": (
        "DSM-108 (Spreadsheet Modeling, Excel)",
        "This is a hands-on Excel course. Reconstruct every formula and "
        "function the instructor types or describes as exact Excel syntax "
        "in code blocks (e.g. =VLOOKUP(A2,$D$2:$F$50,3,FALSE), =SUMIFS(...), "
        "absolute vs relative references), correcting ASR errors from "
        "context and flagging where exact cell ranges/arguments had to be "
        "inferred. Describe each worksheet model's layout (inputs, "
        "decision variables, outputs/objective, constraints), the business "
        "problem it models, and any tool workflows step by step (Solver "
        "settings, Goal Seek, Data Tables, scenario manager, pivot tables, "
        "charts) with the actual numbers used.",
    ),
    "109": (
        "DSM-109 (Mathematical Programming / Operations Research)",
        "Write every optimisation model in full standard form in LaTeX: "
        "decision variables with their meaning and units, the objective "
        "(max/min), each constraint with what it represents, and "
        "non-negativity/integrality. Correct ASR errors on OR terms (e.g. "
        "'simplex', 'slack', 'surplus', 'basic feasible solution', 'dual', "
        "'shadow price', 'reduced cost', 'sensitivity analysis'). For "
        "graphical solutions, describe the feasible region, corner points "
        "and the optimum in words with coordinates and objective values. "
        "For simplex or Solver work, give the steps/tableaus or Solver "
        "settings with the actual numbers. For case discussions (e.g. a "
        "company case), capture the business problem, data and how it was "
        "turned into a model, flagging any numbers you had to infer.",
    ),
    "201": (
        "DSM-201 (Marketing Management)",
        "Capture named marketing frameworks precisely (e.g. STP, 4Ps, value "
        "proposition, customer lifetime value) with each component defined. "
        "For case discussions, record the company, the decision, the data "
        "and numbers used, the options debated and the conclusion. Write out "
        "any metric or formula with its worked numbers. Note examples of "
        "brands and the lesson drawn from each.",
    ),
    "202": (
        "DSM-202 (Organisational Behaviour)",
        "Capture named theories and models (author, components, what they "
        "predict) and keep the distinctions between similar constructs "
        "exact. Summarise cases, experiments, surveys and in-class exercises "
        "with the finding or lesson of each. Summarise personal anecdotes "
        "only for the lesson; do not name students or repeat anything "
        "personal they share.",
    ),
    "203": (
        "DSM-203 (Operations Management)",
        "Capture process and capacity concepts (e.g. bottleneck, throughput, "
        "cycle time, Little's law, inventory, queues, quality) with formulas "
        "and units written out exactly. Reproduce worked numericals step by "
        "step with the actual numbers, and describe process-flow diagrams "
        "and charts in words. For cases, record the data and the decision.",
    ),
    "204": (
        "DSM-204 (Understanding Financial Statements and Functions of Finance)",
        "Give every balance sheet, income statement, cash account and cash "
        "flow statement taught or worked in class as one complete table: every "
        "line item with its figure, every subtotal and the totals, not an "
        "extract or a description. A balance sheet shows all assets and all "
        "liabilities and capital, with both totals. A cash flow statement shows "
        "operating, investing and financing sections with every line, each "
        "section's net cash, the net change, and opening and closing cash. If "
        "only the format was taught, give the full blank format. Check that "
        "each table adds up (both balance sheet sides agree; closing cash "
        "matches the balance sheet). If a figure is missing or unclear in the "
        "transcript, write 'not clear in the recording' in its cell; never "
        "work backwards to fill it or to make a total agree, and say below the "
        "table if it does not add up. Reproduce every journal entry and ratio "
        "as a table too, and show how each transaction affects assets, "
        "liabilities and equity. Write ratio and valuation formulas "
        "exactly (e.g. NPV, WACC) with worked numbers, units and currency. "
        "Define each term and any accounting standard named. Flag any "
        "figure you had to infer from unclear speech.",
    ),
    "205": (
        "DSM-205 (Mathematical and Statistical Methods for Data Science - 1)",
        "Write every definition, theorem and proof step precisely in LaTeX, "
        "with the assumptions stated. Reproduce worked examples in full, "
        "including matrices and vectors, step by step. Correct ASR errors on "
        "mathematical terms from context, and flag any symbol, dimension or "
        "number you had to infer.",
    ),
    "206": (
        "DSM-206 (Database Management System)",
        "Reconstruct schemas, SQL and relational algebra exactly: SQL in "
        "fenced code blocks, relational algebra in LaTeX. Describe ER "
        "diagrams in words (entities, attributes, keys, relationships, "
        "cardinalities). Show normalisation steps with functional "
        "dependencies, and transaction schedules as tables. Correct ASR "
        "errors on DBMS terms and flag any inferred table, column or value.",
    ),
    "207": (
        "DSM-207 (Algorithms)",
        "For each algorithm give the problem statement, the idea, numbered "
        "steps or pseudocode in a fenced block, the correctness argument and "
        "time/space complexity with its derivation. Write recurrences and "
        "asymptotic bounds exactly in LaTeX. Trace worked examples with the "
        "actual input values, and describe diagrams (graphs, trees, tables) "
        "in words. Correct ASR errors on CS terms and flag inferred values.",
    ),
}


# Not applied to term 1, whose notes are already published as they are.
PRIVACY = (
    "These notes are published publicly. Never name a student or class "
    "representative, even in a table: write 'a student'. Leave out roll "
    "numbers, phone numbers, email addresses, meeting links, passcodes and "
    "anything personal a student shares. Naming the instructor is fine.\n\n"
)


# Classes written from another transcript than our Zoom recording (sessions.py, "source").
OTHER_SOURCE = (
    "This was an on-campus class, transcribed by a phone app in a noisy room. Hindi and "
    "mixed Hindi-English speech is often garbled, and the start of the class may be missing. "
    "Write in English. Leave out travel, hostel, food, room and attendance talk, feedback "
    "sessions, students introducing themselves, and talk before and after the class. If part "
    "of the lesson can't be recovered, say so there instead of guessing.\n\n"
)


def infer_code(course_name):
    return re.search(r"\d+", course_name).group(0)


def infer_course_code(transcripts_dir: Path) -> str:
    # transcripts dir's parent is like "dsm102-programming-fundamentals"
    m = re.match(r"dsm(\d+)", transcripts_dir.parent.name, re.IGNORECASE)
    if not m:
        raise RuntimeError(f"Can't infer DSM course code from {transcripts_dir.parent.name}")
    return m.group(1)


class KeyProblem(SystemExit):
    """The API account can't be used (key revoked or wrong, or no credit), so no call will
    work until a person fixes it. A SystemExit, so it passes the "one lecture must not
    stop the rest" handlers, and a script run by hand just prints it and stops."""


KEY_REJECTED = "ANTHROPIC API KEY REJECTED"
NO_CREDIT = "ANTHROPIC ACCOUNT OUT OF CREDIT"


def open_api(req, timeout):
    """urlopen for api.anthropic.com that tells a dead key or account from other errors.
    A dropped connection or a busy server gets two more tries."""
    for wait in (15, 60, None):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 529) or wait is None:
                _api_error(e)
        except OSError:
            if wait is None:
                raise
        time.sleep(wait)


def _api_error(e):
    detail = e.read().decode("utf-8", "replace")
    if e.code == 401:
        raise KeyProblem(f"{KEY_REJECTED}: it was revoked, deleted or mistyped. Make a new one at "
                         "console.anthropic.com and put it in masters/.env as ANTHROPIC_API_KEY") from None
    if e.code == 402 or "credit balance" in detail:
        raise KeyProblem(f"{NO_CREDIT}: add credit at console.anthropic.com") from None
    try:
        detail = json.loads(detail)["error"]["message"]
    except (ValueError, KeyError, TypeError):
        pass
    raise RuntimeError(f"API error {e.code}: {detail[:160]}") from None


def check_key():
    """Raise KeyProblem if the key no longer works. Free: it only lists a model."""
    req = urllib.request.Request("https://api.anthropic.com/v1/models?limit=1", headers={
        "x-api-key": load_api_key(), "anthropic-version": "2023-06-01"})
    try:
        open_api(req, 30).close()
    except (OSError, RuntimeError):
        pass  # offline or a server error: the real calls will report it


def load_api_key():
    for line in ENV_PATH.read_text().splitlines():
        line = line.strip()
        if line.startswith("ANTHROPIC_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise KeyProblem("ANTHROPIC API KEY MISSING: add ANTHROPIC_API_KEY=... to masters/.env")


def build_prompt(course_name, guidance, name, transcript, source=None):
    return (
        f"This is an ASR transcript of a {course_name} graduate lecture, "
        f"session file '{name}'. Speech-to-text errors, filler words, and "
        "classroom chatter are expected -- work around them.\n\n"
        "Produce study notes in Markdown, detailed enough that someone who "
        "didn't attend the lecture can write their own handwritten notes "
        "from this alone. Include:\n"
        "1. A one-paragraph overview of what the session covers.\n"
        "2. A bulleted list of the specific topics/concepts covered, "
        "roughly in the order taught -- include any named theorems, "
        "formulas/equations (written out precisely), definitions, and "
        "worked examples (with the actual numbers/steps used).\n"
        "3. Anything flagged as important for exams/assignments, if "
        "mentioned.\n\n"
        "Formatting rule for any mathematical notation: always use proper "
        "LaTeX delimited with $...$ (inline) or $$...$$ (display), e.g. "
        "$\\int_{-\\infty}^{\\infty} P(x)\\,dx = 1$ or $E[X^2]$. Never use "
        "bare Unicode superscript/subscript characters (e.g. x², ₓᵢ) or "
        "unescaped ^/_ outside a $...$ block -- those don't render "
        "consistently. Apply this to every formula in the notes, not just "
        "the formula-sheet section. Put display maths ($$...$$) on lines of "
        "its own, never mid-sentence. Don't use \\phantom. Write a literal "
        "dollar amount as \\$ (e.g. \\$500), never a bare $ next to "
        "maths. (Your $...$ output is converted afterwards to GitHub's "
        "```math / $`...`$ syntax, so write ordinary LaTeX delimiters.)\n\n"
        f"{guidance}\n\n"
        f"{PRIVACY if term_of(infer_code(course_name)) != 'term1' else ''}"
        f"{OTHER_SOURCE if source else ''}"
        f"Transcript:\n{transcript}"
    )


def call_api(api_key, prompt):
    body = json.dumps({
        "model": MODEL,
        "max_tokens": MAX_TOKENS,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=body,
        headers={
            "content-type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )
    for last in (False, True):
        try:
            with open_api(req, 900) as resp:
                return json.loads(resp.read())
        except (ConnectionError, http.client.IncompleteRead):  # cut off mid-answer
            if last:
                raise


def main():
    transcripts_dir = Path(sys.argv[1]).resolve()
    course_code = infer_course_code(transcripts_dir)
    course_name, guidance = COURSE_GUIDANCE[course_code]
    course_dir_name = transcripts_dir.parent.name  # e.g. "dsm107-managerial-economics"

    api_key = load_api_key()
    notes_dir = NOTES_REPO_DIR / term_of(course_code) / course_dir_name / "lectures"
    notes_dir.mkdir(parents=True, exist_ok=True)

    txt_files = sorted(transcripts_dir.glob("*.txt"))
    targets = sys.argv[2:] if len(sys.argv) > 2 else [p.name for p in txt_files]

    sessions = load_sessions()
    flagged = []  # math issues found in notes saved this run
    for fname in targets:
        p = transcripts_dir / fname
        entry, why = lookup(course_code, p.stem, sessions)
        if entry is None:
            print(f"SKIP (not in sessions.json: {why}):", p.name)
            continue
        name = name_of(entry)
        if name != p.stem:
            print(f"SKIP (stale name, canonical is {name}; run scripts/sync_names.py --fix):", p.name)
            continue
        out_path = notes_dir / (name + ".md")
        if out_path.exists():
            print("SKIP (exists):", out_path.name)
            continue
        transcript = p.read_text(encoding="utf-8")
        word_count = len(transcript.split())
        if word_count == 0:
            print("SKIP (empty transcript, no ASR available):", p.name)
            continue
        print(f"Generating notes: {p.name} ({word_count} words, course {course_code})")
        try:
            data = call_api(api_key, build_prompt(course_name, guidance, p.stem, transcript, entry.get("source")))
        except Exception as e:
            print("  ERROR (API call):", e)
            continue
        stop_reason = data.get("stop_reason")
        text = "".join(block.get("text", "") for block in data.get("content", []))
        usage = data.get("usage", {})
        print(f"  usage: input={usage.get('input_tokens', 0)} output={usage.get('output_tokens', 0)}")
        if stop_reason != "end_turn":
            print(f"  TRUNCATED (stop_reason={stop_reason}) -- NOT saving. "
                  f"Got {len(text.split())} words; raise MAX_TOKENS or split the transcript.")
            continue
        # Verify math delimiters on the raw model output: a mis-paired $ would
        # be converted wrongly below, render as raw LaTeX on GitHub and
        # "Invalid equation" in Notion. Fix the note before syncing it.
        issues = check_math(text)
        # Then rewrite the maths into the only form github.com renders
        # reliably (```math fences, $`...`$ inline; see github_math.py).
        text = to_github(text)
        if entry.get("source"):
            about = f"> Written from a {entry['source']}, not a Zoom recording, so parts may be missing."
            text = re.sub(r"\A(# .*\n|)", lambda m: m.group(0) + ("\n" if m.group(0) else "") + about + "\n\n", text, count=1)
        issues += github_issues(text)
        out_path.write_text(with_front_matter(text, entry), encoding="utf-8")
        print(f"  saved {out_path.name} ({len(text.split())} words, stop_reason={stop_reason})")
        for issue in issues:
            print(f"  VERIFY: {issue}")
            flagged.append(f"{out_path.name}: {issue}")

    # Link the new notes into the previous/next chain.
    update_lectures_dir(notes_dir)

    if flagged:
        print(f"\nVERIFY FAILED: {len(flagged)} math issue(s) -- fix these notes before "
              "syncing (python3 scripts/notion_body.py --check <note.md>; "
              "python3 scripts/github_math.py --check <note.md>):")
        for f in flagged:
            print("  " + f)
        sys.exit(1)


if __name__ == "__main__":
    main()

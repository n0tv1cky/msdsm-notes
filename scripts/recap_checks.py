"""Automatic checks for a drafted recap section. Each returns a list of problems.

numbers():  recomputes every derived figure, and flags figures found neither in the
            lecture notes nor among the recomputed ones.
static():   structure, private details, and code that must not be on the page.
browser():  opens a page in headless Chrome at desktop and phone width, drives every
            control (kit/sweep.js) and compares widget functions with Python.
"""
import ast
import html as htmllib
import math
import re
from statistics import NormalDist

import publish as pub
from build_recap import KIT

NUM_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
FUNCS = {"sqrt": math.sqrt, "exp": math.exp, "log": math.log, "ln": math.log, "log2": math.log2,
         "log10": math.log10, "abs": abs, "round": round, "min": min, "max": max, "sum": sum,
         "comb": math.comb, "factorial": math.factorial, "floor": math.floor, "ceil": math.ceil,
         "normcdf": NormalDist().cdf, "norminv": NormalDist().inv_cdf}
NAMES = {"pi": math.pi, "e": math.e}
OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b,
       ast.Div: lambda a, b: a / b, ast.FloorDiv: lambda a, b: a // b, ast.Mod: lambda a, b: a % b}
ALLOWED_URL = re.compile(r"^https://(fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.jsdelivr\.net/npm/katex@)")


def calc(expr):
    """Evaluate plain arithmetic. Anything else is a ValueError; nothing is executed."""
    def ev(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return n.value
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Pow):
                if abs(b) > 400 or abs(a) > 1e9:
                    raise ValueError("power too large")
                return a ** b
            if type(n.op) in OPS:
                return OPS[type(n.op)](a, b)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.Name) and n.id in NAMES:
            return NAMES[n.id]
        if isinstance(n, (ast.List, ast.Tuple)):
            return [ev(x) for x in n.elts]
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS and not n.keywords:
            args = [ev(x) for x in n.args]
            if n.func.id in ("factorial", "comb") and max(args) > 500:
                raise ValueError("argument too large")
            return FUNCS[n.func.id](*args)
        raise ValueError(f"not plain arithmetic: {ast.dump(n)[:60]}")
    if len(expr) > 2000:
        raise ValueError("expression too long")
    return ev(ast.parse(expr.strip(), mode="eval").body)


def close(got, shown):
    """Equal to within how precisely `shown` is written (or half a percent)."""
    s = repr(int(shown) if shown == int(shown) else shown)
    places = len(s.split(".")[1]) if "." in s and "e" not in s else 0
    return abs(got - shown) <= max(0.51 * 10 ** -places if places or abs(shown) < 1000 else 0, 0.005 * abs(shown), 1e-9)


def visible(html):
    return htmllib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S)))


def figures(text):
    text = re.sub(r"(?<=\d)\{,\}(?=\d)|(?<=\d)\\,(?=\d)", ",", text)
    return {float(t.replace(",", "")) for t in NUM_RE.findall(text) if t.strip(",")}


def untraced(html, notes):
    """Figures on the page that are not in the notes. Small whole numbers are ignored:
    they are mostly counts, list positions and session labels."""
    body = re.sub(r'<p class="module-tag">.*?</p>', " ", html, flags=re.S)
    return sorted(v for v in figures(visible(body)) - figures(notes) if not (v == int(v) and v <= 31))


def numbers(html, notes, rows):
    out, ok = [], set()
    for r in rows:
        try:
            value, got = float(r["value"]), calc(str(r["expr"]))
        except (ValueError, TypeError, KeyError, SyntaxError, ZeroDivisionError, OverflowError) as e:
            out.append(f"could not recompute {str(r.get('shown'))[:60]!r}: {e}")
            continue
        if close(got, value):
            ok.add(value)
        else:
            out.append(f"{str(r.get('shown'))[:80]!r} is wrong: {r['expr']} = {got:.6g}, not {value:g}")
    for v in untraced(html, notes):
        if not any(abs(v - abs(k)) <= 1e-9 * max(1, v) for k in ok):
            out.append(f"the figure {v:g} is neither in the lecture notes nor recomputed from them")
    return out


def static(html, js, mid):
    out = []
    if len(re.findall(r"<section\b", html)) != 1 or f'<section class="module" id="{mid}"' not in html or html.count("</section>") != 1:
        out.append(f'must be exactly one <section class="module" id="{mid}">')
    for tag in ("div", "details", "table", "ul", "ol", "dl", "svg"):
        a, b = len(re.findall(rf"<{tag}\b", html)), html.count(f"</{tag}>")
        if a != b:
            out.append(f"unbalanced <{tag}>: {a} opened, {b} closed")
    ids = re.findall(r'\bid="([^"]+)"', html)
    out += [f"duplicate id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    out += [f"id {i} must start with {mid}" for i in ids if not i.startswith(mid)]
    if re.search(r"<(script|style|iframe|img|link|object|embed|form|base|meta)\b|\son\w+\s*=|javascript:|\b(?:src|href)\s*=\s*[\"'](?!#)", html, re.I):
        out.append("the HTML contains a script, style, image, link, form or inline handler")
    if re.search(r"\b(fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon|eval|Function|importScripts|localStorage|sessionStorage|indexedDB|Worker)\b|\bimport\s*\(|document\.(cookie|write)|\blocation\b|window\.open|</script", js):
        out.append("the script uses the network, storage, navigation or eval")
    links = re.sub(r"https?://www\.w3\.org/\S+", "", visible(html) + "\n" + js)
    out += [f"contains a {i}" for i in pub.pattern_issues(links) if i != "ID-like code"]
    return out


def browser(target, modules=(), widget_checks=()):
    """Problems found by opening `target` (a file path or URL)."""
    from playwright.sync_api import sync_playwright
    url = target if str(target).startswith("http") else target.resolve().as_uri()
    sweep, out = (KIT / "sweep.js").read_text(), []
    with sync_playwright() as p:
        chrome = p.chromium.launch(channel="chrome", headless=True)
        try:
            for label, width in (("desktop", 1200), ("phone", 375)):
                page = chrome.new_page(viewport={"width": width, "height": 850})
                page.set_default_timeout(60000)
                page.route("**/*", lambda route: route.continue_() if route.request.url == page.url or route.request.url.split("?")[0] == url.split("?")[0]
                           or ALLOWED_URL.match(route.request.url) else route.abort())
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)[:200]))
                page.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" and "favicon" not in (m.location or {}).get("url", "") else None)
                page.goto(url, wait_until="networkidle")
                page.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                page.add_script_tag(content=sweep)
                page.wait_for_function("window.__sweep !== undefined")
                r = page.evaluate("window.__sweep")
                out += [f"{label}: script error: {e}" for e in dict.fromkeys(errors + r["errors"])]
                out += [f"{label}: empty text in {e}" for e in r["empty"]]
                out += [f"{label}: drawn outside the chart: {e}" for e in r["offChart"]]
                if r["katexErrors"]:
                    out.append(f"{label}: {r['katexErrors']} formula(s) do not render")
                if r["overflow"] > 1:
                    out.append(f"{label}: the page is {r['overflow']}px wider than the screen")
                bad = page.evaluate("[...document.querySelectorAll('.panel')].filter(p => /\\b(NaN|undefined|Infinity|\\[object)\\b/.test(p.innerText)).map(p => p.id)")
                out += [f"{label}: NaN/undefined shown in {b}" for b in bad]
                if label == "desktop":
                    missing = page.evaluate("ids => ids.filter(i => !document.getElementById(i) || !document.querySelector(`nav.jumpnav a[href='#${i}']`))", list(modules))
                    out += [f"section or menu link missing: {m}" for m in missing]
                    for w in widget_checks:
                        out += widget_problem(page, w)
                page.close()
        finally:
            chrome.close()
    return out


def widget_problem(page, w):
    js = str(w.get("js", ""))
    if not re.fullmatch(r"window\.__recap\.\w+(\.\w+)+\([^;=`]*\)(\.\w+|\[\d+\])*", js):
        return [f"widget check is not a plain call: {js[:80]}"]
    try:
        want, got = calc(str(w["expr"])), page.evaluate(js)
        if isinstance(got, bool) or not isinstance(got, (int, float)) or not abs(got - want) <= max(0.006, 0.005 * abs(want)):
            return [f"widget gives {str(got)[:60]} for {js[:80]}, Python gives {want:.6g}"]
    except Exception as e:
        return [f"widget check failed: {js[:80]}: {str(e).splitlines()[0][:120]}"]
    return []

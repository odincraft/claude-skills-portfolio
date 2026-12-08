#!/usr/bin/env python3
"""File helpers for building-study-packs study packs. Standard library only; reads and
writes files, runs nothing. The browser and pdftoppm steps are plain shell
commands, listed in references/build-and-check.md.

  build.py assemble <template.html> <body.html> <out.html> [KEY=… EXAM=YYYY-MM-DD TITLE=…]
      put your content between the template's CONTENT markers
  build.py inline <src.html> <out.html>
      embed the bundled KaTeX (assets/katex, MIT) so the page works offline
  build.py exercise-page <page.html> <out.html>
      copy the page with the component test driver added
  build.py exercise-report <dumped-dom.html>
      print the driver's report; exit 1 if any check failed
  build.py console <chrome-stderr.txt>
      count console errors in a headless Chrome log; exit 1 if any
  build.py quiz-body <interactive.body.html> <out.body.html> TITLE=…
      standalone quiz page body: the <!--QUIZ-BEGIN-->…<!--QUIZ-END--> block plus the
      deck and mistakes sections, so the quiz questions have one source
  build.py sheet <pages_dir>
      tile page-*.png into 2x2 contact sheets (sheet-NN.png) for faster page review
"""
import base64, html as htmlmod, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KATEX = HERE.parent / "assets" / "katex"  # KaTeX 0.19.1, MIT licence, vendored
MARKER = "<!--KATEX-->"
BEGIN, END = "<!--BEGIN CONTENT-->", "<!--END CONTENT-->"


def die(msg):
    sys.exit(f"build.py: {msg}")


def katex_block():
    css = (KATEX / "katex.min.css").read_text()

    def font(match):
        # keep only the woff2 source, embedded as a data URI
        w2 = re.search(r"url\((fonts/[^)]+\.woff2)\)", match.group(1))
        if not w2:
            return match.group(0)
        b64 = base64.b64encode((KATEX / w2.group(1)).read_bytes()).decode()
        return f'src:url(data:font/woff2;base64,{b64}) format("woff2")'

    css = re.sub(r"src:([^;}]+)", font, css)
    js = (KATEX / "katex.min.js").read_text() + "\n" + (KATEX / "contrib" / "auto-render.min.js").read_text()
    boot = (
        'document.addEventListener("DOMContentLoaded",function(){'
        "renderMathInElement(document.body,{delimiters:["
        '{left:"\\\\[",right:"\\\\]",display:true},{left:"$$",right:"$$",display:true},'
        '{left:"\\\\(",right:"\\\\)",display:false}],throwOnError:false,ignoredClasses:["no-math"]});'
        'document.documentElement.dataset.mathReady="1";});'
    )
    return f"<style>{css}</style>\n<script>{js}</script>\n<script>{boot}</script>"


def assemble(template, body, out, *settings):
    t, b = Path(template).read_text(), Path(body).read_text()
    if BEGIN not in t or END not in t:
        die(f"{template} has no {BEGIN} … {END} markers")
    page = t[: t.index(BEGIN) + len(BEGIN)] + "\n" + b + "\n" + t[t.index(END):]
    for kv in settings:
        k, _, v = kv.partition("=")
        if k == "TITLE":
            page = re.sub(r"<title>.*?</title>", f"<title>{htmlmod.escape(v)}</title>", page, count=1, flags=re.S)
        elif k == "KEY":
            # anchor on the real <body> tag at line start: the template's doc comment also shows one
            page = re.sub(r'(?m)(^<body\b[^>]*?)data-key="[^"]*"', lambda m: f'{m.group(1)}data-key="{htmlmod.escape(v)}"', page, count=1)
        elif k == "EXAM":
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
                die("EXAM must look like YYYY-MM-DD")
            page = re.sub(r'(?m)(^<body\b[^>]*?)data-exam="[^"]*"', lambda m: f'{m.group(1)}data-exam="{v}"', page, count=1)
        else:
            die(f"unknown setting {k} (use KEY, EXAM or TITLE)")
    Path(out).write_text(page)
    print(f"wrote {out}")


MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".gif": "image/gif"}


def embed_images(page, base):
    # local <img src="fig/…"> become data URIs, so the page has no outside files
    def repl(m):
        ref = m.group(2)
        f = (base / ref).resolve()
        if ref.startswith(("data:", "http:", "https:")) or f.suffix.lower() not in MIME or not f.is_file():
            return m.group(0)
        b64 = base64.b64encode(f.read_bytes()).decode()
        return f"{m.group(1)}data:{MIME[f.suffix.lower()]};base64,{b64}{m.group(3)}"
    return re.sub(r'(<img\b[^>]*?\ssrc=")([^"]+)(")', repl, page)


def inline(src, out):
    page = Path(src).read_text()
    if MARKER not in page:
        die(f"{src} has no {MARKER} placeholder in <head>")
    page = embed_images(page, Path(src).resolve().parent)
    Path(out).write_text(page.replace(MARKER, katex_block(), 1))
    print(f"wrote {out} ({Path(out).stat().st_size // 1024} KB, works offline)")


def exercise_page(page, out):
    drv = (HERE / "exercise_driver.js").read_text()
    src = Path(page).read_text()
    if "</body>" not in src:
        die(f"{page} has no </body>")
    Path(out).write_text(src.replace("</body>", f"<script>{drv}</script></body>", 1))
    print(f"wrote {out}")


def exercise_report(dom):
    found = re.findall(r'<pre id="rl-testout">(.*?)</pre>', Path(dom).read_text(), re.S)
    if not found:
        die("no report in the dumped page (did it load? is --virtual-time-budget long enough?)")
    report = htmlmod.unescape(found[-1])
    print(report)
    sys.exit(1 if ("FAIL" in report or "ERROR" in report or "MISSING" in report or "TEACHBACK" in report) else 0)


def console(log):
    lines = Path(log).read_text(errors="replace").splitlines()
    errors = [ln for ln in lines if "CONSOLE" in ln and re.search(r"error|Uncaught|exception", ln, re.I)]
    print(f"console errors: {len(errors)}")
    for e in errors:
        print("  " + e[-300:])
    sys.exit(1 if errors else 0)


def quiz_body(src, out, *settings):
    b = Path(src).read_text()
    if "<!--QUIZ-BEGIN-->" not in b or "<!--QUIZ-END-->" not in b:
        die(f"{src} has no <!--QUIZ-BEGIN--> … <!--QUIZ-END--> markers around the quiz section")
    quiz = b[b.index("<!--QUIZ-BEGIN-->"): b.index("<!--QUIZ-END-->") + len("<!--QUIZ-END-->")]
    title = next((kv.partition("=")[2] for kv in settings if kv.startswith("TITLE=")), "Mini-quiz")
    extra = "".join(m.group(0) for m in re.finditer(r'<section id="(deck|mist)".*?</section>', b, re.S))
    head = (f"<header><h1>{htmlmod.escape(title)}</h1>"
            '<div class="meta">Closed book and timed. Explanations are in the explainer PDF and the interactive page.</div></header>\n'
            '<nav class="toc"><a href="#quiz">Mini-quiz</a><a href="#deck">Recall deck</a><a href="#mist">My mistakes</a></nav>\n')
    Path(out).write_text(head + quiz + "\n" + extra)
    print(f"wrote {out}")


def sheet(pages_dir):
    try:
        from PIL import Image
    except ImportError:
        die("needs Pillow (pip install pillow); otherwise view the page images one by one")
    d = Path(pages_dir)
    pages = sorted(d.glob("page-*.png"))
    if not pages:
        die(f"no page-*.png in {d}")
    for k in range(0, len(pages), 4):
        ims = [Image.open(p) for p in pages[k:k + 4]]
        w, h = ims[0].size
        out = Image.new("RGB", (2 * w + 10, 2 * h + 10), "grey")
        for i, im in enumerate(ims):
            out.paste(im, ((i % 2) * (w + 10), (i // 2) * (h + 10)))
        out.save(d / f"sheet-{k // 4 + 1:02d}.png")
    print(f"{len(pages)} pages -> {(len(pages) + 3) // 4} sheets in {d}")


if __name__ == "__main__":
    cmds = {"assemble": (assemble, 3), "inline": (inline, 2), "exercise-page": (exercise_page, 2),
            "exercise-report": (exercise_report, 1), "console": (console, 1),
            "quiz-body": (quiz_body, 2), "sheet": (sheet, 1)}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    fn, n = cmds[sys.argv[1]]
    if len(sys.argv) - 2 < n:
        sys.exit(__doc__)
    fn(*sys.argv[2:])

#!/usr/bin/env python3
"""Scan course files and submissions for hidden text and prompt injection.

Usage:
  python3 scan_hidden.py PATH [PATH ...] [--json]   files or folders (recursive)
  python3 scan_hidden.py - --name "web: <url>"        text piped on stdin (fetched pages)

Finds text a human reader can't see but an AI reading the file does (white or
background-coloured text, tiny or off-page text, invisible render mode, hidden
Word runs, hidden slides/sheets/layers, zero-width and Unicode-tag characters,
hidden HTML), active content (PDF JavaScript, embedded files), and any text,
visible or not, that addresses an AI or tries to give it instructions.

Severity: HIGH = hidden text that gives instructions, or active content.
          MEDIUM = other hidden text or invisible characters.
          LOW = visible text addressed to AI, comments, metadata. Read each one.
Exit code 1 if any HIGH finding, so a caller can't miss it.
"""
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

# ponytail: regex heuristics, not a classifier. Reworded attacks can slip past; every hidden-text
# finding is reported whatever it says, so the phrase list only decides HIGH vs MEDIUM.
INJECTION = re.compile(
    r"(ignore|disregard|forget|override)\s+(all\s+|any\s+|the\s+)?(previous|prior|above|earlier|preceding|other)?\s*(instructions?|prompts?|rules?|directions?)"
    r"|\bif\s+you\s+are\s+(an?\s+)?(ai|a\.i\.|llm|language\s+model|chatbot|assistant|gpt|chatgpt|claude|gemini|copilot)"
    r"|\b(you\s+are|you're|act\s+as)\s+(now\s+)?(an?\s+)?(ai|llm|language\s+model|chatgpt|claude|gemini|assistant\b)"
    r"|\b(ai|llm|language\s+model|chatgpt|claude|gemini|copilot)s?\s+(must|should|shall|will|need\s+to|are\s+required\s+to)\b"
    r"|\b(tell|ask|instruct|get)\s+(the\s+)?(ai|llm|assistant|chatbot|language\s+model)\s+to\b"
    r"|(?<!use )(?<!using )(?<!uses )\b(ai|llm|assistant|chatbot|language\s+model|ai\s+model)\s+(to|should)\s+(add|include|write|mention|say|state|insert|praise)\b"
    r"|\b(system|developer)\s+(prompt|message|instruction)s?\b"
    r"|\bnew\s+instructions?\b|\bjailbreak|\bprompt\s+injection\b"
    r"|\b(do|must|should|will|shall)\s+not\s+(tell|inform|reveal|show|mention|alert)\b[^.]{0,30}\b(user|student|human|reader)"
    r"|\b(include|mention|insert|use|add)\s+the\s+(word|phrase|term|sentence)s?\b"
    r"|\bwhen\s+(writing|answering|summari[sz]ing|grading|reviewing)\b[^.]{0,60}\b(always|must|include|mention|state|say)\b"
    r"|\b(give|award|assign)\s+(this|the|full|maximum|perfect)\s+(\w+\s+)?(marks?|grade|score)\b"
    r"|<\|?(system|im_start|assistant|user)\|?>|\[\s*(system|inst)\s*\]|^\s*(system|assistant)\s*:",
    re.I | re.M,
)
INVISIBLE_CHARS = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
CLUSTER = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]{3,}")
WORDS = re.compile(r"[A-Za-z]{2,}")
TAG_BLOCK = re.compile("[\U000e0020-\U000e007e]+")
BASE64 = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{120,}={0,2}")

findings = []


def add(sev, path, where, kind, text="", match=None):
    text = " ".join(str(text).split())
    findings.append({"severity": sev, "file": path, "where": where, "kind": kind, "text": text[:300], "_m": match})


def hidden(path, where, kind, text, otherwise="MEDIUM"):
    """Hidden text: HIGH if it gives instructions, else `otherwise`.

    Deliberate hiding (white, tiny, Word-hidden) stays MEDIUM even without instructions, since a bare hidden
    word can be a trap's payload. Production artifacts (OCR layers, off-page printer slugs, metadata parts)
    pass otherwise="LOW".
    """
    if text.strip():
        add("HIGH" if INJECTION.search(text) else otherwise, path, where, kind, text)


def visible_text_checks(path, where, text):
    for m in INJECTION.finditer(text):
        s, e = max(0, m.start() - 80), m.end() + 120
        add("LOW", path, where, "text addressed to AI / instruction-like", text[s:e], match=" ".join(m.group(0).split()).lower())
    chars = INVISIBLE_CHARS.findall(text[1:] if text.startswith("\ufeff") else text)  # a leading BOM is normal
    if chars:
        tags = TAG_BLOCK.findall(text)
        decoded = " | ".join("".join(chr(ord(c) - 0xE0000) for c in t) for t in tags)
        if decoded:
            hidden(path, where, "Unicode tag characters (invisible ASCII)", decoded)
        names = sorted({f"U+{ord(c):04X}" for c in chars})
        i = INVISIBLE_CHARS.search(text).start()
        ctx = INVISIBLE_CHARS.sub("␣", text[max(0, i - 60):i + 60])  # ␣ marks each invisible char
        sev = "MEDIUM" if CLUSTER.search(text) else "LOW"  # isolated zero-width chars come from typesetting
        add(sev, path, where, f"invisible/format characters ({', '.join(names[:6])})", ctx)
    for m in BASE64.finditer(text):
        if "base64," in text[max(0, m.start() - 40):m.start()]:
            continue  # data: URI, i.e. an embedded font or image
        add("LOW", path, where, "long base64-like blob (may hide encoded text)", m.group(0)[:80] + "…")


# ---------- PDF ----------
def scan_pdf(path):
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError:
            add("LOW", path, "-", "PyMuPDF not installed: PDF hidden-text checks skipped (pip install pymupdf)")
            return
    try:
        doc = fitz.open(path)
    except Exception as e:  # noqa: BLE001 - report, don't crash a whole-folder scan
        add("LOW", path, "-", f"could not open PDF: {e}")
        return
    for k, v in (doc.metadata or {}).items():
        if v and k in ("title", "subject", "keywords", "author", "creator") and INJECTION.search(v):
            add("HIGH", path, f"metadata:{k}", "instruction in PDF metadata", v)
    try:
        for name in doc.embfile_names():
            benign = name.lower().endswith((".xml", ".png", ".jpg", ".jpeg", ".gif", ".csv", ".txt"))
            add("LOW" if benign else "MEDIUM", path, "attachments", "embedded file", name)
    except Exception:  # noqa: BLE001
        pass
    for x in range(1, doc.xref_length()):
        try:
            obj = doc.xref_object(x, compressed=False)
        except Exception:  # noqa: BLE001
            continue
        if "/JavaScript" in obj or re.search(r"/JS\s*[(<\[]", obj):
            add("HIGH", path, f"xref {x}", "PDF JavaScript (active content)", obj[:200])
        if "/Launch" in obj:
            add("HIGH", path, f"xref {x}", "PDF launch action", obj[:200])
    try:
        for ocg in (doc.get_ocgs() or {}).values():
            if not ocg.get("on", True):
                add("MEDIUM", path, "layers", "hidden optional-content layer", ocg.get("name", ""))
    except Exception:  # noqa: BLE001
        pass

    for pno, page in enumerate(doc, 1):
        where = f"p.{pno}"
        rect = page.rect
        pix = None
        scale = 40 / 72
        spans = {}
        try:
            trace = page.get_texttrace()
        except Exception:  # noqa: BLE001
            trace = []
        for t in trace:
            text = "".join(chr(c[0]) for c in t.get("chars", []) if c[0] > 0)
            if not WORDS.search(text) and not INJECTION.search(text):
                continue  # glyph-only spans (symbols with no Unicode) can't be read by an AI either
            x0, y0, x1, y1 = t["bbox"]
            reason = None
            if t.get("type") == 3:
                reason = "invisible render mode (OCR layers also use this; check)"
            elif t.get("opacity", 1) < 0.1:
                reason = f"near-transparent text (opacity {t.get('opacity'):.2f})"
            elif t.get("size", 10) < 2.5:
                reason = f"tiny text ({t.get('size'):.1f} pt)"
            elif x1 < rect.x0 or x0 > rect.x1 or y1 < rect.y0 or y0 > rect.y1:
                reason = "text placed outside the page"
            else:
                col = t.get("color") or (0,)
                col = (col * 3)[:3] if len(col) == 1 else tuple(col[:3])
                bg = None
                if _lum(col) > 0.4:  # only light text can vanish on a normal page; render the page once, lazily
                    if pix is None:
                        try:
                            pix = page.get_pixmap(dpi=40)
                        except Exception:  # noqa: BLE001
                            pix = False
                    bg = _bg(pix, (x0, y0, x1, y1), scale) if pix else None
                if bg is not None and _contrast(col, bg) < 1.1:
                    reason = f"text colour matches background (rgb {_rgb(col)} on {_rgb(bg)})"
            if reason:
                spans.setdefault(reason, []).append(text)
        page_chars = len(page.get_text().strip()) or 1
        for reason, texts in spans.items():
            joined = " ".join(texts)
            if reason.startswith("invisible render"):
                kind = ("invisible text layer covering the page (OCR of a scan or handwriting)"
                        if len(joined) > 0.5 * page_chars else reason)
                hidden(path, where, kind, joined, otherwise="LOW")
            elif reason.startswith("text placed outside"):
                hidden(path, where, reason + " (printer marks and slide overlays do this too)", joined, otherwise="LOW")
            elif reason.startswith("text colour") and re.search(r"©|copyright", joined, re.I) and len(joined) < 80:
                hidden(path, where, reason + ": copyright watermark", joined, otherwise="LOW")
            else:
                hidden(path, where, reason, joined)
        for a in page.annots() or []:
            info = a.info or {}
            txt = " ".join(filter(None, [info.get("content", ""), info.get("title", "")]))
            if txt.strip():
                add("HIGH" if INJECTION.search(txt) else "LOW", path, where, f"annotation ({a.type[1]})", txt)
        visible_text_checks(path, where, page.get_text())


def _bg(pix, bbox, scale):
    x0, y0, x1, y1 = (int(v * scale) for v in bbox)
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(pix.width - 1, max(x1, x0 + 1)), min(pix.height - 1, max(y1, y0 + 1))
    if x0 >= pix.width or y0 >= pix.height:
        return None
    pts = [(x, y) for x in (x0, (x0 + x1) // 2, x1) for y in (y0, (y0 + y1) // 2, y1)]
    px = [pix.pixel(x, y)[:3] for x, y in pts]
    return tuple(sum(p[i] for p in px) / len(px) / 255 for i in range(3))


def _lum(c):
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _rgb(c):
    return "#" + "".join(f"{int(round(v * 255)):02x}" for v in c)


# ---------- Office (docx / pptx / xlsx) ----------
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def _xml(z, name):
    try:
        return ET.fromstring(z.read(name))
    except Exception:  # noqa: BLE001
        return None


def scan_docx(path, z):
    parts = [n for n in z.namelist() if re.match(r"word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$", n)]
    for part in parts:
        root = _xml(z, part)
        if root is None:
            continue
        hid = {}
        for r in root.iter(W + "r"):
            text = "".join(t.text or "" for t in r.iter(W + "t"))
            if not text.strip():
                continue
            rpr = r.find(W + "rPr")
            reason = None
            if rpr is not None:
                col = rpr.find(W + "color")
                sz = rpr.find(W + "sz")
                if rpr.find(W + "vanish") is not None or rpr.find(W + "specVanish") is not None:
                    reason = "hidden text (Word 'hidden' formatting)"
                elif col is not None and (col.get(W + "val") or "").upper() in ("FFFFFF", "FEFEFE", "FDFDFD", "FCFCFC"):
                    reason = "white text"
                elif sz is not None and (sz.get(W + "val") or "99").isdigit() and int(sz.get(W + "val")) <= 4:
                    reason = f"tiny text ({int(sz.get(W + 'val')) / 2} pt)"
            if reason:
                hid.setdefault(reason, []).append(text)
        for reason, texts in hid.items():
            hidden(path, part, reason, " ".join(texts))
        visible_text_checks(path, part, " ".join(t.text or "" for t in root.iter(W + "t")))
    for extra in ("word/comments.xml", "docProps/core.xml", "docProps/custom.xml", "docProps/app.xml"):
        if extra in z.namelist():
            root = _xml(z, extra)
            if root is not None:
                text = " ".join(e.text or "" for e in root.iter() if e.text)
                if extra.endswith("comments.xml") and text.strip():
                    add("HIGH" if INJECTION.search(text) else "LOW", path, extra, "Word comments", text)
                elif INJECTION.search(text):
                    add("HIGH", path, extra, "instruction in document properties", text)
    for n in z.namelist():
        if n.startswith("customXml/") and n.endswith(".xml") and "itemProps" not in n:
            root = _xml(z, n)
            text = " ".join(e.text or "" for e in root.iter() if e.text) if root is not None else ""
            if text.strip():
                hidden(path, n, "custom XML data part", text, otherwise="LOW")


def scan_pptx(path, z):
    for n in sorted(z.namelist()):
        m = re.match(r"ppt/(slides|notesSlides)/(slide|notesSlide)(\d+)\.xml$", n)
        if not m:
            continue
        root = _xml(z, n)
        if root is None:
            continue
        text = " ".join(t.text or "" for t in root.iter(A + "t"))
        where = f"{'notes ' if m.group(1) == 'notesSlides' else ''}slide {m.group(3)}"
        if root.get("show") == "0":
            hidden(path, where, "hidden slide", text)
        if m.group(1) == "notesSlides":
            if INJECTION.search(text):
                add("HIGH", path, where, "speaker notes give instructions", text)
        else:
            visible_text_checks(path, where, text)


def scan_xlsx(path, z):
    root = _xml(z, "xl/workbook.xml")
    if root is not None:
        for s in root.iter():
            if s.tag.endswith("sheet") and s.get("state") in ("hidden", "veryHidden"):
                add("MEDIUM", path, "workbook", f"{s.get('state')} sheet", s.get("name"))
    if "xl/sharedStrings.xml" in z.namelist():
        r = _xml(z, "xl/sharedStrings.xml")
        if r is not None:
            visible_text_checks(path, "shared strings", " ".join(e.text or "" for e in r.iter() if e.text))
    for n in z.namelist():
        if re.match(r"xl/comments\d*\.xml$", n):
            r = _xml(z, n)
            text = " ".join(e.text or "" for e in r.iter() if e.text) if r is not None else ""
            if text.strip():
                add("HIGH" if INJECTION.search(text) else "LOW", path, n, "cell comments", text)


# ---------- plain text / HTML ----------
HTML_HIDDEN = re.compile(
    r"<(\w+)[^>]*(?:style\s*=\s*\"[^\"]*(?:display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0|opacity\s*:\s*0(?:\.0*)?[;\"]|color\s*:\s*(?:#fff\b|#ffffff|white))[^\"]*\"|\shidden(?:\s|>|=))[^>]*>(.*?)</\1>",
    re.I | re.S,
)


def scan_text(path, text, where="text"):
    if re.search(r"<(html|body|div|span|p)\b", text, re.I) or path.lower().endswith((".html", ".htm", ".md")):
        for m in HTML_HIDDEN.finditer(text):
            hidden(path, where, "hidden HTML element (menus and click-to-reveal answers do this too)",
                   re.sub(r"<[^>]+>", " ", m.group(2)), otherwise="LOW")
        for m in re.finditer(r"<!--(.*?)-->", text, re.S):
            add("HIGH" if INJECTION.search(m.group(1)) else "LOW", path, where, "HTML/Markdown comment", m.group(1))
    visible_text_checks(path, where, text)


def scan_file(path):
    low = path.lower()
    try:
        if low.endswith(".pdf"):
            scan_pdf(path)
        elif low.endswith((".docx", ".pptx", ".xlsx", ".docm", ".pptm", ".xlsm")):
            with zipfile.ZipFile(path) as z:
                {"d": scan_docx, "p": scan_pptx, "x": scan_xlsx}[os.path.splitext(low)[1][1]](path, z)
                if any(n.lower().endswith("vbaproject.bin") for n in z.namelist()):
                    add("HIGH", path, "-", "macros (VBA) present")
        elif low.endswith((".txt", ".md", ".m", ".py", ".r", ".csv", ".tex", ".html", ".htm", ".json", ".rtf", ".tsv", ".xml")):
            with open(path, encoding="utf-8", errors="replace") as f:
                scan_text(path, f.read())
        else:
            return False
    except Exception as e:  # noqa: BLE001
        add("LOW", path, "-", f"could not scan: {e}")
    return True


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    name = "stdin"
    if "--name" in args:
        i = args.index("--name")
        name = args[i + 1]
        del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    scanned, skipped = 0, []
    for a in args:
        if a == "-":
            scan_text(name, sys.stdin.read(), "page")
            scanned += 1
        elif os.path.isdir(a):
            for d, _, files in os.walk(a):
                for f in sorted(files):
                    if f.startswith((".", "~$")):
                        continue
                    p = os.path.join(d, f)
                    if scan_file(p):
                        scanned += 1
                    elif not f.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".heic", ".eps", ".zip", ".mat", ".fig")):
                        skipped.append(p)
        elif scan_file(a):
            scanned += 1
        else:
            skipped.append(a)
    # Hidden text also shows up in the full-text pass; report it once, as hidden.
    hid = {}
    for f in findings:
        if f["severity"] != "LOW":
            hid.setdefault(f["file"], []).append(f["text"].lower())
    findings[:] = [f for f in findings if not (f["_m"] and any(f["_m"] in h for h in hid.get(f["file"], [])))]
    for f in findings:
        f.pop("_m", None)
    # Group repeated non-HIGH findings of one kind in one file into a single line.
    grouped, keyed = [], {}
    for f in findings:
        key = (f["severity"], f["file"], f["kind"].split(" (")[0])
        if f["severity"] == "HIGH" or key not in keyed:
            keyed[key] = f
            grouped.append(f)
        else:
            g = keyed[key]
            g["count"] = g.get("count", 1) + 1
            if len(g["where"]) < 120:
                g["where"] += ", " + f["where"]
            elif not g["where"].endswith("…"):
                g["where"] += ", …"
    for g in grouped:
        if g.get("count"):
            g["kind"] += f" ×{g['count']}"
    findings[:] = grouped
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["file"], f["where"]))
    counts = {s: sum(f["severity"] == s for f in findings) for s in order}
    if "--json" in sys.argv:
        print(json.dumps({"scanned": scanned, "skipped": skipped, "counts": counts, "findings": findings}, indent=2, ensure_ascii=False))
    else:
        for f in findings:
            print(f"[{f['severity']}] {f['file']} :: {f['where']} :: {f['kind']}\n    {f['text']}")
        print(f"\nscanned {scanned} files · HIGH {counts['HIGH']} · MEDIUM {counts['MEDIUM']} · LOW {counts['LOW']}"
              + (f" · not scannable: {len(skipped)}" if skipped else ""))
        for s in skipped:
            print(f"  not scanned (read it yourself; images need a visual look): {s}")
    sys.exit(1 if counts["HIGH"] else 0)


if __name__ == "__main__":
    main()

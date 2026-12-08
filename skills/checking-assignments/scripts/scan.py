#!/usr/bin/env python3
"""Flag surface-level AI-writing tells in a text file (or '-' for stdin).

Usage: python3 scan.py FILE [--json]
Surface patterns only; structural ones (significance padding, fiction choices)
need a human/LLM read. See ../references/.
"""
import json
import re
import sys

# ponytail: regex heuristics, not a classifier; false positives expected, read each hit.
PATTERNS = {
    "ai-vocabulary": r"\b(additionally|boasts?|bolster(ed|s)?|crucial|delve[sd]?|delving|emphasiz(e|es|ed|ing)|enduring|enhanc(e|es|ed|ing)|foster(s|ed|ing)?|garner(s|ed)?|highlight(s|ed|ing)?|interplay|intricac(y|ies)|intricate|landscape|meticulous(ly)?|pivotal|robust|showcas(e|es|ed|ing)|tapestry|testament|underscor(e|es|ed|ing)|valuable|vibrant|align(s|ed)? with|leverag(e|es|ed|ing)|multifaceted|seamless(ly)?|realm|holistic|nuanced|resonat(e|es|ed|ing)|embark(s|ed)?|navigat(e|es|ing) the|deep dive|quietly|universally)\b",
    "significance-padding": r"\b(stands? as|serves? as|is a testament|is a reminder|(pivotal|crucial|vital|significant|key) (role|moment)|reflects? (the )?broader|setting the stage|marking a|marks a|represents? a (significant )?shift|turning point|evolving landscape|focal point|indelible mark|deeply rooted|enduring legacy|lasting (impact|legacy))\b",
    "copula-avoidance": r"\b(serves? as|stands? as|functions? as|operates? as|boasts|refers to)\b",
    "ing-tail-analysis": r",\s+(highlighting|underscoring|emphasizing|reflecting|symbolizing|ensuring|fostering|contributing to|enhancing|showcasing|demonstrating|illustrating|cementing|solidifying)\b",
    "negative-parallelism": r"\b(not (just|only|merely|simply)\b[^.]{0,80}\bbut\b|it'?s not\b[^.]{0,60}[,;—-]+\s*it'?s\b|\brather than\b)",
    "vague-attribution": r"\b(experts (say|argue|believe)|observers (have )?(noted|cited)|industry reports|some critics|many (believe|argue)|widely (regarded|considered|interpreted)|several sources)\b",
    "vague-connection": r"\b(in connection with|connected (with|to)|in association with|associated with)\b",
    "hedging-disclaimer": r"\b(it'?s (important|worth|crucial) to (note|remember)|while (specific )?details are (limited|scarce)|not widely (documented|available|known)|based on (the )?available information|maintains? a low profile)\b",
    "challenges-formula": r"\b(despite [^.]{0,40}challenges|faces? (several|many|numerous) challenges|future (outlook|prospects)|the future of [^.]{0,40} lies)\b",
    "promo-puffery": r"\b(nestled|in the heart of|groundbreaking|renowned|diverse array|rich (cultural )?(heritage|history|tradition)|natural beauty|commitment to|breathtaking|must-visit)\b",
    "chatbot-residue": r"(\b(certainly|of course|great question|absolutely right|i hope this helps|let me know if|would you like|is there anything else|here is a|here's a|as of my last|in summary|in conclusion|to summarize)\b|\[your name\]|insert_\w+|utm_source=chatgpt)",
    "fiction-cliche": r"\b(breath (she|he|they) didn'?t know|let out a breath|something shifted|the weight of|a beat\b|throat (tightened|closed)|chest tightened|smelled of|scent of|ozone|petrichor)",
}
EMDASH = re.compile(r"—|\s--\s")
TRIPLET = re.compile(r"\b(\w+(?: \w+)?), (\w+(?: \w+)?),? and (\w+(?: \w+)?)\b")


def scan(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, pat in PATTERNS.items():
            for m in re.finditer(pat, line, re.I):
                hits.append({"line": n, "pattern": name, "match": m.group(0)})
        for m in TRIPLET.finditer(line):
            hits.append({"line": n, "pattern": "rule-of-three", "match": m.group(0)})
    words = len(re.findall(r"\w+", text)) or 1
    sents = [len(re.findall(r"\w+", s)) for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    mean = sum(sents) / len(sents) if sents else 0
    sd = (sum((x - mean) ** 2 for x in sents) / len(sents)) ** 0.5 if sents else 0
    stats = {
        "words": words,
        "em_dashes": len(EMDASH.findall(text)),
        "em_dashes_per_100_words": round(100 * len(EMDASH.findall(text)) / words, 2),
        "sentences": len(sents),
        "mean_sentence_len": round(mean, 1),
        "sentence_len_sd": round(sd, 1),  # low sd (<5) with many sentences = uniform rhythm
        "hits": len(hits),
        "hits_per_100_words": round(100 * len(hits) / words, 2),
    }
    return hits, stats


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    hits, stats = scan(text)
    if "--json" in sys.argv:
        print(json.dumps({"stats": stats, "hits": hits}, indent=2))
        return
    for h in hits:
        print(f"L{h['line']:<4} {h['pattern']:<22} {h['match']}")
    print("\n" + "  ".join(f"{k}={v}" for k, v in stats.items()))


if __name__ == "__main__":
    main()

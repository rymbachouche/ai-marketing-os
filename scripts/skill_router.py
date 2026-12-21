#!/usr/bin/env python3
"""Name the skill that fits a message, before Claude answers.

Two sources of trigger words, scored together:
  1. WORDS below: phrases people really use. When the router picks
     the wrong skill, fix the list here, the same day.
  2. The quoted phrases in each skill's description ('is it clear', ...),
     read live, so a new skill routes without editing this file.

Prints at most two skills. Prints nothing for one-word answers ("yes", "ok"),
for a message that already names one of these skills with /, or when nothing matches.

Run by the UserPromptSubmit hook in .claude/settings.json.
Test:  python3 scripts/skill_router.py "can you double check this"
"""
import glob
import json
import os
import re
import sys

SKILLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".claude", "skills")

# skill -> regexes on the words people really use (lowercase). Keep each line short.
PLACE = (r"(the |an? )?((an?other|new|foreign) (country|market)|gulf|gcc|mena|middle east|africa|europe|asia|latam|uae|dubai|"
         r"abu dhabi|saudi( arabia)?|ksa|riyadh|qatar|kuwait|bahrain|oman|egypt|jordan|lebanon|morocco|tunisia|algeria|nigeria|"
         r"kenya|ghana|senegal|south africa|france|germany|spain|italy|portugal|netherlands|belgium|switzerland|poland|sweden|"
         r"ireland|uk|united kingdom|turkey|usa?|united states|canada|mexico|brazil|india|pakistan|singapore|indonesia|"
         r"japan|korea|china|australia)")

WORDS = {
    "setup": [r"\bset ?up\b", r"\bget to know my business\b", r"\bwhere (do i|to) start\b"],
    "goal-maths": [r"\b(is|are) (my|our|the) (goal|target)s? (realistic|doable|possible)\b", r"\bgoal\b.{0,40}\b(realistic|doable|possible)\b", r"\bis .{1,40} (this|next) year (realistic|doable|possible)\b", r"\b(goal|target|numbers?) adds? up\b", r"\bwork (it|this|the goal) backwards?\b", r"\bhow many (deals|leads|meetings|clients|customers|sales) do (i|we) need\b"],
    "go-abroad": [r"\b(go|going|expand|expanding|sell|selling|launch|launching) (abroad|overseas|international(ly)?|global(ly)?)\b",
                  r"\b(launch|expand|open|move|sell)(ing)? (up )?(in|into|to) " + PLACE + r"\b", r"\benter(ing)? " + PLACE + r"\b",
                  r"\bready for " + PLACE + r"\b", r"\b(can|should) we (go|sell .{1,30}) (to|in) " + PLACE + r"\b",
                  r"\bopen(ing)? an? (office|branch) in " + PLACE + r"\b", r"\binternationali[sz]"],
    "check": [r"\bis (it|this) (good|clear|the best)\b", r"\b(cross|double) ?-?check\b", r"\bbreak (this|it)\b", r"\bcheck (this|my|our)\b",
              r"\bis (my|our) (homepage|website|page|pitch|headline|linkedin|bio|profile|deck|value proposition)( header| description)? (good|clear|ok)\b", r"\bhere'?s (our|my) (website|homepage|pitch)\b"],
}

# Everyday sentences that use the same words but want no skill
SKIP = (r"\bset ?up (a|an|the) (meeting|call)\b|\b(is|are|was) set ?up\b|\bhave a set ?up\b|\bbreak (it|this) (into|down)\b|"
        r"\b(i'll|i will|let me|i need to) (double )?check\b|\bcheck (my|our) (email|emails|inbox|calendar|phone)\b|"
        r"\bcheck the (date|time)\b|\bbest (time|day|place)\b|\b(weather|outside)\b|\balready (sell|selling)\b")


def descriptions():
    """Read the quoted trigger phrases from every skill's description."""
    out = {}
    for f in glob.glob(os.path.join(SKILLS, "*", "SKILL.md")):
        name = os.path.basename(os.path.dirname(f))
        with open(f, encoding="utf-8", errors="replace") as fh:
            head = fh.read(3000)
        m = re.search(r"^description:\s*(.*)$", head, re.M)
        phrases = re.findall(r"(?:^|[\s(,])'(.{6,60}?)'(?=[\s,.;:)]|$)", m.group(1)) if m else []
        out[name] = [p.lower() for p in phrases if len(p.split()) >= 2]
    return out


def route(text):
    t = " ".join(text.lower().replace("\u2019", "'").split())
    if len(t.split()) < 2 and not re.match(r"^(setup|check|goal|abroad)\b", t):
        return []
    if re.search(SKIP, t):
        return []
    have = descriptions()
    named = "|".join(re.escape(n) for n in have)
    if named and re.search(r"(^|\s)/(" + named + r")(?![\w-])", t):  # already named a skill
        return []
    scores = {}
    for name, pats in WORDS.items():
        if name not in have:
            continue
        for p in pats:
            m = re.search(p, t)
            if m:
                scores.setdefault(name, [0, m.group(0)])
                scores[name][0] += 2
    for name, phrases in have.items():
        for p in phrases:
            if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", t):
                scores.setdefault(name, [0, p])
                scores[name][0] += 3
    ranked = sorted(scores.items(), key=lambda kv: -kv[1][0])
    return [(n, s[1]) for n, s in ranked[:2]]


def main():
    try:  # Windows consoles: never crash on an accent or an arrow
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    if "--hook" in sys.argv:
        try:
            text = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}").get("prompt", "")
        except Exception:
            return
    else:
        text = " ".join(sys.argv[1:])
    hits = route(text)
    if not hits:
        return
    names = " and ".join(f'/{n} (matched "{w}")' for n, w in hits)
    print(f'Skill router: this message may fit {names}. If it does, run it and open the answer with '
          f'"Using /{hits[0][0]}." If it does not, ignore this line and just answer.')


if __name__ == "__main__":
    main()

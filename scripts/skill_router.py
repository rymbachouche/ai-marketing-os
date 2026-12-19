#!/usr/bin/env python3
"""Name the skill that fits a message, before Claude answers.

Two sources of trigger words, scored together:
  1. WORDS below: the team's real phrasing, typos included. When the router picks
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
    "setup": [r"\bset ?up\b", r"\bget to know my business\b", r"\bwhere do i start\b"],
    "goal-maths": [r"\b(is|are) (my|our|the) (goal|target)s? (realistic|doable|possible)\b", r"\bwork (it|this|the goal) backwards?\b", r"\bhow many (deals|leads|meetings|clients|customers) do (i|we) need\b"],
    "go-abroad": [r"\b(go|going|expand|expanding|sell|selling|launch|launching) (abroad|overseas|international(ly)?|global(ly)?)\b",
                  r"\b(launch|expand|open|move|sell)(ing)? (up )?(in|into|to) " + PLACE + r"\b", r"\benter(ing)? " + PLACE + r"\b",
                  r"\bready for " + PLACE + r"\b", r"\binternationali[sz]"],
    "check": [r"\bis (it|this) (good|clear|the best)\b", r"\b(cross|double) ?-?check\b", r"\bbreak (this|it)\b", r"\bcheck (this|my)\b"],
}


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
    t = " ".join(text.lower().split())
    if len(t.split()) < 2 and not re.match(r"^(setup|check|goal|abroad)\b", t):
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
    print(f'Skill router: this message fits {names}. Run it and open the answer with '
          f'"Using /{hits[0][0]}." If it does not fit, say why in five words.')


if __name__ == "__main__":
    main()

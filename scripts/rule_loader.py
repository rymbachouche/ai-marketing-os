#!/usr/bin/env python3
"""Load the rule notes that fit a message, before Claude answers.

Each rule lives in its own note in rules/, with a `triggers:` line in its
frontmatter and a `## Core` section. This script finds the notes whose trigger
words appear in the message and prints their Core, so the rule is in front of
Claude at the moment it applies, not buried in a long file read once.

  python3 scripts/rule_loader.py --hook        # from the hook (reads JSON on stdin)
  python3 scripts/rule_loader.py "some text"   # test which rules a message loads

A rule that should have loaded and did not: add the word to its `triggers:` line.
"""
import json
import pathlib
import re
import sys

RULES = pathlib.Path(__file__).resolve().parents[1] / "rules"
MAX_NOTES = 3  # at most 3 rules a message; the ones with the most matching words win


def notes():
    out = []
    for f in sorted(RULES.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^triggers:\s*(\[.*\])\s*$", t, re.M)
        try:
            trig = json.loads(m.group(1)) if m else []
        except ValueError:
            print(f"Rule loader: bad triggers line in {f.name}, skipped. Fix its JSON.")
            trig = []
        core = t.split("## Core", 1)[1].split("\n## ", 1)[0].strip() if "## Core" in t else ""
        out.append({"name": f.stem, "triggers": trig, "core": core})
    return out


def route(text):
    low = " " + re.sub(r"\s+", " ", text.lower().replace("\u2019", "'")) + " "
    hits = []
    for n in notes():
        # Whole words only, so "ad" never matches "add", "ad2" or "postpone" "post"
        found = [w for w in n["triggers"]
                 if re.search(r"(?<!\w)" + re.escape(w.lower()) + r"(?!\w)", low)]
        if found:
            hits.append((len(found), n, found))
    hits.sort(key=lambda h: -h[0])
    return hits[:MAX_NOTES]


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
    print("Rules that fit this message (follow them; open the note for the full text):")
    for _, n, found in hits:
        print(f"- {n['name']} (matched: {', '.join(found)}): {n['core']}")


if __name__ == "__main__":
    main()

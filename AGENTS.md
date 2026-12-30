# For Codex, and any AI tool that reads AGENTS.md

This project works in Claude Code and in Codex. The instructions are the same; only the start differs.

1. Read `CLAUDE.md` first and follow it. Where it says "Claude", it means you
2. Claude Code picks the skill and the rules by itself, before each message. You do it by hand: choose the
   skill below that fits what the person said, open its file, and follow it. If none fits, just answer
3. Then look in `rules/` for a note whose trigger words are in the message, and follow it
4. A name like `/check` in any file means the skill with that name

## Skills

- `.claude/skills/check/SKILL.md`: Run this before anything goes public - website, pitch, post, ad, email, deck - or on 'is this good', 'check this', 'is it clear', 'break this', 'cross check', 'is my homepage good', 'look at my LinkedIn'. Finds what would stop a customer, then gives the fixes.
- `.claude/skills/go-abroad/SKILL.md`: Run this before a startup enters a new country - 'are we ready to go abroad', 'should we expand to another country', 'is it time to go international', 'can we sell in a new market', 'international readiness'. Scores 15 areas from A to E, shows what is weak, unknown or blocking, and says what to test before you commit money.
- `.claude/skills/goal-maths/SKILL.md`: Run this when a goal needs checking against reality - 'is my goal realistic', 'how many deals do I need', 'work it backwards', 'can we hit this number', 'how many leads do I need'. Works the goal backwards to what has to happen every week, then says if it adds up.
- `.claude/skills/setup/SKILL.md`: Run this first, or when brain/business.md is empty or still the template, or on 'set up', 'start', 'get to know my business', 'where do I start'. Up to 10 questions, 3 at a time, then a first read of the main constraint and the first step.

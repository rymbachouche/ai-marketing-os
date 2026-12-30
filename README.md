# ai-marketing-os

**A second brain that runs go-to-market with you, when it's just you.**

[![tests](https://github.com/rymbachouche/ai-marketing-os/actions/workflows/tests.yml/badge.svg)](https://github.com/rymbachouche/ai-marketing-os/actions/workflows/tests.yml)

Built by me, [Rym Bachouche](https://www.linkedin.com/in/rymbachouche), from two things: the
go-to-market method I teach at People of Growth, which has supported 600+ ventures across MENA,
Africa and Europe since 2022, and the AI system I run my own marketing team on today.

For founders and small teams with little budget, little marketing experience and little time,
who want AI to do the work and make it fit *their* business. Built first for startups that want to
sell in a new country.

> This repo is a showcase. Four skills run for free: `/setup`, `/goal-maths`, `/go-abroad`
> and `/check`. The full second brain is in private testing.

## Why it's different

Most AI marketing tools write content. This one coaches, the way I coach founders: it finds the real
problem first, then moves you one step at a time.

| When a founder says | An AI writing tool | This brain, with the questions I ask founders |
| --- | --- | --- |
| "We need more sales" | Writes cold emails | Is it really a sales problem? Who buys, why do they buy, and where do they already meet? Most of the time it's a go-to-market problem |
| "Our customers are SMEs in Europe" | Writes for SMEs in Europe | If it's for everyone, it's for no one. Who is ready to buy *now*? Name 10 who would take your call this week |
| "Here's our website" | Rewrites it | **The five-second test.** Can a stranger say what you do, and what your value proposition is, just by looking at your homepage header? And at your LinkedIn or social media description? Now try it on a phone |
| "We want 10 clients by the end of the year" | Agrees | How many months can you really sell? If it's 4, that's 2 to 3 signed a month. If you win 1 in 5, that's 12 to 13 serious conversations, every month. Do you have them? |
| "We lost the deal" | Writes a follow-up | They had reasons to say no. Do you really know them, or are you guessing? |
| "Nobody answers our emails" | Writes more emails | Which association, club or partner do your buyers already trust? Offer to teach something useful there. You sell without selling |
| "Let's launch in a new country" | Writes a launch plan | Why there, and why now? Can you pay for 12 months without counting on sales? I score 15 areas first: weak fundamentals only get bigger abroad |

Every diagnosis ends the way my coaching reports do: **"Your main constraint is X, not Y."** One
bottleneck, named, instead of ten scattered worries. Then one next step.

## The journey

```mermaid
flowchart LR
    S[SETUP<br/>10 questions,<br/>your main constraint] --> E[EXPLORE<br/>go-to-market roadmap,<br/>market, value]
    E --> D[DISCOVER<br/>ideal customer,<br/>10 real names]
    D --> V[DEVELOP<br/>message, channels,<br/>content]
    V --> M[MASTER<br/>growth, sales,<br/>partnerships]
    M -.->|the market answers| E
    style S fill:#e8f5e9
```

Go-to-market is a process, not a one-time project. Each step adds a piece to one living plan, and
the loop goes round again when customers answer.

| Step | What you walk away with |
| --- | --- |
| **Setup** (free) | Your business on one page, and your main constraint named |
| **Goal maths** (free) | Your goal worked back to a weekly number, and a straight answer: does it add up? |
| Explore | A go-to-market roadmap: product, market, message and channel that fit; one 90-day goal worked backwards |
| Discover | An ideal customer you can defend, 10 real names, and the 5 questions to ask them |
| Develop | One message your customer would repeat to a friend; the channel where they already look |
| Master | A pipeline that adds up, a partner channel ("sell without selling"), and the lessons kept |
| **Ready to go abroad?** (free) | 15 areas scored for one country, four must-haves that can stop it, your weakest three, and what to test first |
| **Check** (free) | Any page, post or pitch tested before a customer sees it |

## See it on an example

[`examples/ai-startup-going-abroad/`](examples/ai-startup-going-abroad/) follows a 12-person UK startup with an AI
tool for finance teams, entering one new country: the UAE. I chose the UAE because I live and work here, so
it is the market I know best. In my experience it is also an easier first step into the region. Many
startups make the same move: in 2025, 75% of the 1,690 startups backed by Dubai Chamber of Digital
Economy were global firms, and AI and fintech were among the biggest groups ([WAM, January 2026](https://www.wam.ae/en/article/bycu82i-dubai-chamber-digital-economy-supports)).

You'll see what the brain produced at each step: the setup, the constraint it found, the customer
it narrowed to, the message, and the pipeline maths. And what each free skill returned:

- [`business.md`](examples/ai-startup-going-abroad/business.md): what `/setup` wrote
- [`goal-maths.md`](examples/ai-startup-going-abroad/outputs/goal-maths.md): 15 customers worked back to the win rate they need: more than 1 in 6. Verdict: can't say yet. The way out: a narrower customer, and a test on 10 conversations
- [`go-abroad.md`](examples/ai-startup-going-abroad/outputs/go-abroad.md): 49%, a D, and why four must-haves come before the score
- [`check.md`](examples/ai-startup-going-abroad/outputs/check.md): their homepage header, and their LinkedIn description, failed and fixed

## How it works

Plain English in, the right skill and the right rules out. For the phrases it knows, you don't
need the commands.

```mermaid
flowchart LR
    U["You type:<br/>'is my goal realistic?'"] --> H{{UserPromptSubmit hook}}
    H --> R[skill_router.py<br/>names the skill that fits]
    H --> L[rule_loader.py<br/>loads only the rules<br/>this message needs]
    R --> C[Claude]
    L --> C
    C --> S[".claude/skills/<br/>setup · goal-maths ·<br/>go-abroad · check"]
    S --> B[("brain/<br/>business · decisions · lessons")]
    B -. read first, every session .-> C
```

- **Routing.** A hook runs before every message. [`skill_router.py`](scripts/skill_router.py) suggests a skill from
  phrases people really use, plus the trigger phrases in each skill's description, so a new skill
  routes without code changes
- **Rules that load when they apply.** Each rule is one note in [`rules/`](rules/) with trigger
  words and a short core. [`rule_loader.py`](scripts/rule_loader.py) puts the matching ones in
  front of Claude, three at most. A long rulebook read once at the start gets followed less than a short rule shown
  at the moment it matters
- **Memory in plain files.** Your business, decisions and lessons live in `brain/`, read at the
  start of every session. Nothing to set up, no database
- **Tested.** [`tests/`](tests/) checks that plain sentences reach the right skill, short answers
  route nowhere, every rule loads on its own words and not inside other words, and the hooks survive
  accents, bad input and a missing Python. They run on Mac, Windows and Linux on every push (the
  hook commands themselves are run on Mac and Linux)

## Built for how people actually work

Founders building alone are juggling ten things. So the brain is built to keep them moving, not to
add homework:

- **One next step on screen**, with a real time estimate. Never a list of 30
- **"Step 2 of 5 done. Next: your message."** You never have to ask where you are
- **"Where was I?"** works after a week away: your next step is saved. So does "I'm stuck": you get one 5-minute way in
- **Ideas get parked** in a list, so they don't derail today's task
- **Questions come with their options.** Pick one, or say your own
- **No guilt words.** "Waiting since Tuesday", never "overdue"
- **Ship at 100.** Every task has a "done =" line, so you stop polishing at 200
- **It remembers.** Your business, decisions and lessons live in plain files. So you don't explain it twice
- **It's told not to make things up.** No invented numbers, customers or testimonials: it asks.
  Still read what it writes
- **It writes, you publish.** Nothing goes out without you
- **It learns.** Correct it twice on the same thing and it offers to make it a rule

In this preview these habits are instructions Claude follows, in [`CLAUDE.md`](CLAUDE.md). In the full
second brain each one has its own skill.

## Try the free part

You need one of these:

- **[Claude Code](https://claude.com/claude-code)**, on a paid Claude plan. It finds the skill and the rules by itself
- **[Codex](https://developers.openai.com/codex)**. It reads [`AGENTS.md`](AGENTS.md) and opens the skill from there. I tried one of the four skills this way, `/goal-maths`

**The easy way, without a terminal**

1. On this page, press the green **Code** button, then **Download ZIP**. Unzip it
2. Open the [Claude desktop app](https://claude.com/download), go to the **Code** tab, and choose the unzipped folder: the one that contains `CLAUDE.md`
3. Say yes when it asks if you trust the folder. The two small scripts it runs are in [`scripts/`](scripts/)

**With a terminal**, one line at a time (for Codex, the last line is `codex`):

```
git clone https://github.com/rymbachouche/ai-marketing-os.git
cd ai-marketing-os
claude
```

Then type `/setup`. About 5 minutes for the first 3 questions. Then `/goal-maths` on your 12-month goal,
`/go-abroad` if a new country is next (about 30 minutes), and `/check` on your homepage or your pitch.
Or just say it: "is my goal realistic?", "are we ready to go abroad?", "check this".

The automatic choice of skill needs [Python 3](https://www.python.org/downloads/), and on Windows also
[Git for Windows](https://git-scm.com/downloads/win). I tested it on a Mac, and GitHub tests it on Linux. I haven't
tried it on a Windows computer. Without them the skills still work: you type `/setup` yourself.

To run the tests: `python3 -m unittest discover tests` (on Windows: `python -m unittest discover tests`). They run on Mac, Windows and Linux on every push.

Your answers are saved in `brain/` on your computer, and Git ignores them, so they don't get pushed
by mistake. Claude reads them during the session, like anything else you share with it.

## What I believe

- If it's for everyone, it's for no one
- Nobody buys a product. Everybody buys value
- If you're not solving a pain, you can only sell on trust
- Fall in love with the problem you're solving, not the solution
- Fix the process first, then add AI
- It's not translation. It's localizing the meaning

## About

I'm a go-to-market and growth executive: 17+ years taking B2B SaaS, AI and data products to market
across EMEA and the GCC. I lead marketing at CNTXT AI, and I founded People of Growth, a
go-to-market and venture-building practice that has supported 600+ ventures.

Some tools inside the method are well-known and credited where used: Jobs to be Done (Clayton
Christensen, Tony Ulwick), OKRs (John Doerr), the four fits (Brian Balfour). The 15 Ps come from the internationalisation
training I co-led at People of Growth, adapted here from an export-readiness questionnaire to
software and services.

[LinkedIn](https://www.linkedin.com/in/rymbachouche) · Only want the launch skills? [gtm-marketing-skills](https://github.com/rymbachouche/gtm-marketing-skills)

## Rights

© 2026 Rym Bachouche. All rights reserved. You may clone this repo and run the four free skills
for your own business, and edit your own copy for that use. Publishing, redistributing or reselling
any part of it, or using it to build a product or service for others, needs written permission.

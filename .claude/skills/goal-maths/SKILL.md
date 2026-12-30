---
name: goal-maths
description: "Run this when a goal needs checking against reality - 'is my goal realistic', 'how many deals do I need', 'work it backwards', 'can we hit this number', 'how many leads do I need'. Works the goal backwards to what has to happen every week, then says if it adds up."
---

# Goal maths

**Goal:** one goal worked backwards to what must happen every week, and a straight answer: does it add up?

## Ask only what's missing

Read `brain/business.md` first. Then, at most 3 at a time:

1. **The goal,** and by when. Customers: new ones, or the total? Revenue: which kind (table below)?
2. **Already coming:** from today's customers, less those likely to leave, and from open deals
3. **Price:** what one customer pays, how often, and any free period
4. **Months to sign:** the months left, less set-up, less the time from first meeting to signed.
   The goal is customers who pay, or monthly revenue at the end? Take any free period off too
5. **Win rate:** serious conversations in the last months, and how many became customers. Take both counts
6. **Time:** hours a week someone can spend selling

## From the goal to customers

| The goal counts | One new customer adds |
| --- | --- |
| Customers | 1 |
| Revenue **signed** in the period | The full contract value |
| **Monthly** revenue at the end | One month's price × the share of new customers still paying then |
| Revenue **earned** in the period | The monthly price × the months they pay inside it, on average, free months off |

**Customers to find = (goal − already coming) ÷ what one new customer adds.** Count "already coming" the same
way as the goal. Open deals count at value × win rate, once. Zero or less? The goal
is already covered. Customers who pay once add what they buy before the end.

## The maths, shown in plain lines

An example, not your numbers:

```
Goal:              90,000 earned in the next 12 months
Already coming:    54,000 (today's customers, and open deals × win rate)
To find:           36,000
Months to sign:    6 (12, less 4 of set-up, less 2 to close a sale): months 7 to 12
One customer adds: 1,000 a month × 2.5 paid months = 2,500
                   (first month free, so 5, 4, 3, 2, 1 or 0 months)
Customers to find: 36,000 ÷ 2,500 = 14.4, so 15. At a full year each, it would look like 3
Win rate:          3 out of 15 conversations = 1 in 5 (their count, small)
Conversations:     14.4 ÷ 6 × 5 = 12 a month, about 3 a week
People to reach:   1 conversation for 10 reached (guess) = 120 a month
Time it takes:     28 people a week × 10 min + 3 calls × 40 min = about 6.5 hours a week (guess)
They have:         6 hours a week
If they win 1 in 10: about 13 hours a week
```

- Calculate with `python3` and exact numbers. Round only what you show
- Mark `(guess)` on every number they didn't give, with where it came from
- **No win rate yet?** Don't borrow one. Turn it round: win rate needed = customers to find ÷ the conversations their
  hours allow. In the example, 6 hours a week allow about 67 in 6 months: they must win a little more than 1 in 5
- Few conversations so far? Show a worse rate too, as above. They choose it

Say the answer first when the missing numbers cannot change it. People buy without talking to you? Count visits or orders instead of conversations, and items for each buyer.

## The verdict

One of four, in one line:

- **Adds up.** Only with a win rate they counted and hours they have. Here is the weekly number to track
- **Tight.** It works only if <the one number that has to change>
- **Can't say yet.** <The number> is missing. Say what it would have to be, and the smallest test: for example, count
  the next 10 serious conversations
- **Doesn't add up.** Also when the win rate needed is over 100%, even with no rate of their own. Give 3 options that differ in kind:
  - change the goal (smaller, or later)
  - change the maths (a narrower customer who wins more often, a higher price, a partner who brings deals)
  - change the means (more hours, or money for help)

  Pick one and say why. Name the trap: often "more outreach" when the win rate is the problem

## Write it down

Add to `brain/business.md` under `## Goal maths`: the date, the kind of goal, the lines above, the verdict, the
weekly number. A decision goes in `brain/decisions.md`.

Close with: "Your weekly number is <N conversations>. Next: <one action>, about N minutes."

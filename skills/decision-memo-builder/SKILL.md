---
name: decision-memo-builder
description: Turns a "should we X?" decision into an interactive decision board (sliders for what matters, a live recommendation, the runner-up) plus a 1-page memo that forces a yes/no. Falls back to a plain-text scorecard and memo where files can't be made. Use when drafting a memo for a leadership decision, a scope cut, a buy/build/partner call, a roadmap slip, or any choice between 2 to 4 options.
---

# Decision Memo Builder

Produces two things from one conversation:

1. **A decision board** people can click: sliders for what matters, a live recommendation, the runner-up, and what would flip the answer.
2. **A 1-page memo** that updates with the board and copies out as plain text.

## Output: board or plain text

**If you can create files, make the board.**

1. Write the decision as JSON, in the same shape as [`examples/build-or-buy.json`](examples/build-or-buy.json).
2. Run `python3 <folder that holds this SKILL.md>/scripts/build_board.py decision.json decision-board.html`. It lists anything missing. No packages needed.
   Without Python, copy `assets/board-template.html` and replace `__BOARD_DATA__` with the JSON, writing every `<` as `\u003c`.
3. Show the HTML file to the user, as an artifact or preview if you can. In chat, give only the pick, the runner-up and what would flip it.

**If you can't create files, or the user wants text,** reply with this scorecard, then the memo:

```
| What matters (weight) | Option A | Option B | Option C |
|---|---|---|---|
| Speed (8) | 3 | 9 | 7 |
| Control (5) | 9 | 4 | 7 |
| Weighted score /10 | 5.3 | 7.1 | 7.0 |

Pick: Option B. Runner-up: Option C.
What would flip it: Option C wins if control rises to 6 or more.
```

Weighted score = sum of (weight × score) ÷ sum of weights.

### Rules for the numbers
- **Weights are the user's.** Ask what matters most (0 to 10). If you must guess, say so.
- **Scores run 1 to 10, and 10 is always good.** Name criteria that way: "Low cost", not "Cost".
- **Every score needs a reason** the reader can check. Mark estimates as estimates and never invent a source.
- **Write the full case, risks and ask for every option,** because moving a slider can make any of them the pick.
- **Don't tune scores to get the answer you want.** If the result is within 0.25 points, call it close.
- Set `"illustrative": true` when the numbers are made up.

---

## The memo

A 1-page memo that forces a decision. Not a status update. Not a brief. Not a FYI. The reader walks away knowing exactly what they are being asked to approve, by when, and why.

---

## Memo DNA — four non-negotiables

Every decision memo must pass all four. If the draft fails one, rewrite. Do not ship a memo that fails Memo DNA.

1. **Brutal brevity** — 1 page, ~400 words max. Every sentence earns its place or gets cut.
2. **Storyline clarity (SCP)** — Situation → Complication → Resolution flow. Reader never asks "so what?"
3. **Decision-forcing** — Last line is a yes/no ask with owner and date. Never "further analysis needed."
4. **Evidence density** — Every claim backed by a number, quote, or source. No adjectives doing load-bearing work.

---

## Structure

### Title (≤10 words)
Name the **decision**, not the topic.
- ✅ "Sunset legacy reporting engine by Q3"
- ❌ "Reporting strategy update"

### Context (3–4 sentences)
State of the world *before* the ask. Facts only. Baseline numbers. No history-of-the-universe framing.

### Complication (2–3 sentences)
What changed, or what's at risk if we don't decide now. Include the number that makes this urgent.
- ✅ "Usage down 15% QoQ; 3 enterprise deals ($1.2M) flagged the gap in Q1 QBRs."
- ❌ "Usage has been declining and customers are concerned."

### Options (2–3 options, 1–2 lines each)
Mutually exclusive. Each option gets:
- **Name**
- One-line description
- The single most important trade-off (cost, time, or risk)

Do not sneak a recommendation in here.

### Recommendation (1 short paragraph)
State the chosen option and why it wins on the decision criteria that matter most. Cite the evidence that tips the call.

### Risks & Mitigations (≤3 bullets)
The top 3 things that could go wrong, each paired with a 1-line mitigation. Not a risk inventory — the three the reader would actually ask about.

### The Ask (1 line)
A specific yes/no request with an owner and a date.
- ✅ "Approve sunset by EOD Friday; Sarah owns migration plan by 5/1."
- ❌ "Let's discuss next steps."

---

## Process

1. **Interview before drafting.** Ask the user:
   - Who is the reader? (CEO, VP, peer)
   - What decision do they need to make?
   - What's the deadline?
   - What are the real 2–3 options, and which do you think wins?
   - What evidence do you have? (Numbers, quotes, benchmarks)
   - What matters most in this choice, and how much? (2 to 5 criteria, 0 to 10 each)

2. **Draft in Memo DNA order.** Title → Context → Complication → Options → Recommendation → Risks → Ask.

3. **Run the four tests.** For each section, confirm it passes Memo DNA. Flag any that fail.

4. **Cut 30%.** First drafts are always too long. Strip adjectives, hedging ("potentially," "may," "could possibly"), and throat-clearing.

5. **Stress-test the ask.** Can the reader answer yes or no from the memo alone? If not, sharpen.

---

## Worked Example 1: Tooling Migration (illustrative)

**Title**
Switch engineering + product from Jira to Linear by 5/30

**Context**
~60 engineers and PMs on Jira today. $48K/yr in licenses. 4 active projects, custom workflows, 6 years of history. Engineering NPS on tooling = 4/10 in the Q1 survey.

**Complication**
Jira admin role has been open 4 months; no single owner maintaining workflows. Two teams (Growth, Platform) ran Linear pilots in Q1 — 30% faster issue creation, 50% less "which field is required" confusion. Renewal is due 5/30 and auto-renews at +12%.

**Options**
1. **Stay on Jira** — $54K next year, zero migration cost, continued tooling friction.
2. **Migrate to Linear** — $36K/yr, ~6 weeks of migration work, cleaner UX, loses some Jira-specific reports.
3. **Run Linear + Jira in parallel for 6 months** — hedged, doubled cost ($90K), splits team context.

**Recommendation**
Migrate to Linear. Saves $18K/yr, ends the 4-month admin vacancy, and two pilot teams already validate the productivity win (60 people × 1 hr/wk saved ≈ $300K/yr loaded). The "lost reports" risk is low — exec dashboards already live in Looker, not Jira.

**Risks & Mitigations**
- 6 years of Jira history → export to a read-only archive; no lift-and-shift.
- Custom workflow loss → document the top 3 workflows, rebuild in Linear before cutover.
- Team resistance → give Growth + Platform leads ownership of internal comms.

**The Ask**
Approve Linear migration by 5/30. Priya owns migration plan; Alex cancels Jira renewal.

---

## Worked Example 2: Scope Cut (illustrative)

**Title**
Cut AI-tagging from v2 launch — approve by EOD

**Context**
v2 is committed for 5/15. Current scope: 8 features, ~1,800 engineer-hours estimated. Team capacity = 1,400 hours remaining.

**Complication**
We're 400 hours over. AI-tagging alone = 350 hours and blocks 3 other teams' integrations if it slips.

**Options**
1. **Ship all 8, slip 3 weeks** — breaks GTM commits to 4 design partners.
2. **Cut AI-tagging, ship 5/15** — scope fits, saves 350 hrs, feature defers 6 weeks.
3. **Cut 2 smaller features, keep AI-tagging** — fits scope but breaks onboarding funnel.

**Recommendation**
Cut AI-tagging. Launch date > this feature. AI-tagging ranked #6 in customer survey (n=42). Cutting the 2 smaller features would break a conversion funnel we validated last quarter (+18% activation).

**Risks & Mitigations**
- GTM already promised AI-tagging → update positioning memo this week.
- Team morale dip → announce v2.1 date (7/1) alongside the cut.
- Competitor parity → no competitor ships it today; 6-week delay = low risk.

**The Ask**
Approve cutting AI-tagging from v2 by EOD. Alex updates GTM narrative; Jordan re-plans v2.1.

---

## Anti-patterns

- ❌ Bullet-point soup with no storyline
- ❌ "We should consider..." — decision-averse hedging
- ❌ Missing numbers — "significant impact," "major risk," "strong signal"
- ❌ Recommendation leaked into the Options section
- ❌ Ask that's just "discuss next steps"
- ❌ > 1 page — if you need more, split into memo + appendix

---

## When to Use

- Leadership decision requests (buy/build, hire, cut, pivot)
- Roadmap calls (ship / slip / cut)
- Scope trade-offs (cut X to save Y)
- Strategic pivots
- Any moment a peer or exec needs a yes/no from you

## When NOT to Use

- FYI updates → use a status note
- Brainstorms → use `issue-tree-builder`
- Broader strategic narratives → use `scpr-framework`
- Presentations → use `storyline-builder`
- Post-review quality check → pair with `mckinsey-critic`

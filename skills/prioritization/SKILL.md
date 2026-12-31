---
name: prioritization
description: Score and rank features, initiatives, and tasks with proven prioritization frameworks (RICE, Impact/Effort, Value/Complexity, Weighted Scoring) and return a clean table you can share with stakeholders. Use when a product manager or team must choose what to build next, compare competing options, or defend a roadmap order.
---

# Prioritization

Pick the right framework, score the options, and end with a call: what to do first, what to drop, and what would change the answer.

## 1. Pick the framework

Use the one the user names. Otherwise recommend one and say why in a sentence.

| Situation | Framework |
|---|---|
| Reach and effort can be estimated; the ranking must be defended | **RICE** |
| Quick call, sprint planning, or little data | **Impact/Effort** |
| Engineering risk or technical debt drives the choice | **Value/Complexity** |
| The business has its own criteria | **Weighted Scoring** |

## 2. Score

### RICE
`(Reach × Impact × Confidence) / Effort`

- **Reach:** people or accounts affected per period. Use the same unit and period for every item.
- **Impact:** 0.25 minimal, 0.5 low, 1 medium, 2 high, 3 massive
- **Confidence:** 50%, 80% or 100%. Below 50%, validate before scoring.
- **Effort:** person-months

| Item | Reach | Impact | Confidence | Effort | RICE | Rank |
|---|---|---|---|---|---|---|

### Impact/Effort and Value/Complexity
Rate both axes High or Low. If an item feels "medium", compare it with the others and force a side.

| | Low effort / complexity | High effort / complexity |
|---|---|---|
| **High impact / value** | Quick win: do first | Big bet: plan and resource |
| **Low impact / value** | Fill-in: if time allows | Money pit: drop |

- **Value** covers business value, user value and strategic fit.
- **Complexity** covers build difficulty, dependencies, risk and upkeep.

| Item | Impact | Effort | Quadrant | Rank | Next move |
|---|---|---|---|---|---|

### Weighted Scoring
Agree 3 to 5 criteria and weights that total 100% **before** scoring. Score each 1 to 10, where 10 is always good (10 on effort means easy, 10 on risk means safe). Total = sum of score × weight.

Starting point: strategic fit 30%, customer value 25%, revenue 20%, effort 15%, risk 10%.

| Item | Strategic (30%) | Customer (25%) | Revenue (20%) | Effort (15%) | Risk (10%) | Total | Rank |
|---|---|---|---|---|---|---|---|

## 3. When data is missing

Don't stop. Either ask 2 or 3 questions (who asked for it, how many users would touch it, is it a must-have for a segment), or estimate and carry on.

- Mark every estimate `(est.)` and give the reasoning.
- Use ranges, not false precision. Score from the midpoint.
- Never present a guess as an industry benchmark. Cite a source or call it an assumption.

## 4. Output

1. **The call:** what to do first and what to drop, in one or two sentences
2. **Framework:** which one and why, in one sentence
3. **Table:** ranked, with the calculation visible for RICE and Weighted Scoring
4. **What could flip it:** the one or two inputs that would change the ranking
5. **Validate next:** a short checklist of assumptions, with who can confirm each

Before sending, check that ranks follow the scores. If you recommend a different order, say why.

Keep it to one page. A framework informs the decision; it doesn't make it.

## Worked example (illustrative numbers)

**Input:** "Use RICE on Gantt charts, Slack integration and custom fields. 5,000 active teams, 4 engineers, targeting enterprise."

**The call:** Build Slack integration first, then custom fields. Drop Gantt charts for now.

**Framework:** RICE, because the team count gives a real base for reach.

| Item | Reach (teams/quarter) | Impact | Confidence | Effort | RICE | Rank |
|---|---|---|---|---|---|---|
| Slack integration | 4,000 (est.) | 2 | 100% | 2.0 | (4,000 × 2 × 1.0) / 2.0 = **4,000** | 1 |
| Custom fields | 3,500 (est.) | 1 | 80% | 2.8 | (3,500 × 1 × 0.8) / 2.8 = **1,000** | 2 |
| Gantt charts | 1,000 (est.) | 1 | 80% | 4.0 | (1,000 × 1 × 0.8) / 4.0 = **200** | 3 |

**What could flip it:** Not much for first place. Slack still leads if its reach is halved. Gantt moves up only if a large segment, such as construction, won't buy without it.

**Validate next:**
- [ ] Slack effort of 2 person-months (engineering lead)
- [ ] Custom field needs, from 5 enterprise customers (PM)
- [ ] Whether any open deal depends on Gantt (sales)

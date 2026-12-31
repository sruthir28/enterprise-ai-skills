# Enterprise AI Skills

**Bring a messy decision. Leave with something you can send.** 16 consulting frameworks from a former McKinsey consultant, as skills for Claude and other AI tools.

[![One question becomes an issue tree, a stakeholder map, a memo, a ranking and a deck](assets/skills.gif)](assets/skills.mp4)

*Made-up example, styled for the film. Charts and decks come out as real PowerPoint. Most other skills reply in text today. [Watch with sound](assets/skills.mp4).*

## Pick a skill

<p>
<a href="skills/issue-tree-builder/SKILL.md"><img src="assets/cards/issue-tree-builder.png" width="24%" alt="Issue Tree: Break a messy problem down."></a>
<a href="skills/hypothesis-tree/SKILL.md"><img src="assets/cards/hypothesis-tree.png" width="24%" alt="Hypothesis Tree: Bet on an answer. Test it."></a>
<a href="skills/scpr-framework/SKILL.md"><img src="assets/cards/scpr-framework.png" width="24%" alt="SCPR Story: Make your case in four beats."></a>
<a href="skills/synthesis/SKILL.md"><img src="assets/cards/synthesis.png" width="24%" alt="Synthesis: Turn messy notes into three insights."></a>
<a href="skills/prioritization/SKILL.md"><img src="assets/cards/prioritization.png" width="24%" alt="Prioritize: Rank what comes first."></a>
<a href="skills/ai-use-case-scorer/SKILL.md"><img src="assets/cards/ai-use-case-scorer.png" width="24%" alt="AI Use Cases: Find the AI ideas worth doing."></a>
<a href="skills/data-insights-simple/SKILL.md"><img src="assets/cards/data-insights-simple.png" width="24%" alt="Data Insights: Seven answers from any spreadsheet."></a>
<a href="skills/decision-memo-builder/SKILL.md"><img src="assets/cards/decision-memo-builder.png" width="24%" alt="Decision Memo: Get a yes or no."></a>
<a href="skills/top-down-memo/SKILL.md"><img src="assets/cards/top-down-memo.png" width="24%" alt="Top-Down Memo: Lead with the answer."></a>
<a href="skills/storyline-builder/SKILL.md"><img src="assets/cards/storyline-builder.png" width="24%" alt="Storyline: Every slide title makes a point."></a>
<a href="skills/stakeholder-map/SKILL.md"><img src="assets/cards/stakeholder-map.png" width="24%" alt="Stakeholder Map: Know who to win over."></a>
<a href="skills/meeting-prep-kit/SKILL.md"><img src="assets/cards/meeting-prep-kit.png" width="24%" alt="Meeting Prep: Walk in ready."></a>
<a href="skills/workshop-designer/SKILL.md"><img src="assets/cards/workshop-designer.png" width="24%" alt="Workshop Designer: Leave with a decision."></a>
<a href="skills/mckinsey-charts/SKILL.md"><img src="assets/cards/mckinsey-charts.png" width="24%" alt="McKinsey Charts: PowerPoint charts you can edit."></a>
<a href="skills/deck-pipeline/SKILL.md"><img src="assets/cards/deck-pipeline.png" width="24%" alt="Deck Pipeline: From storyline to finished deck."></a>
<a href="skills/mckinsey-critic/SKILL.md"><img src="assets/cards/mckinsey-critic.png" width="24%" alt="McKinsey Critic: Tough feedback before they see it."></a>
</p>

## Install

In Claude Code:

```text
/plugin marketplace add sruthir28/enterprise-ai-skills
/plugin install enterprise-ai-skills@enterprise-ai-skills
```

<details>
<summary><b>claude.ai, Cursor, Codex, Gemini and others</b></summary>

| Tool | Command or steps |
|---|---|
| **claude.ai, Claude Desktop** | Customize → Plugins → Add → Add marketplace → `sruthir28/enterprise-ai-skills` |
| **Codex** | `codex plugin marketplace add sruthir28/enterprise-ai-skills`, then type `/plugins` inside `codex` |
| **ChatGPT desktop app** | Add this repo's marketplace file as a local marketplace. This needs a local copy of the repo and works in the desktop app only. |
| **GitHub Copilot** | `copilot plugin install sruthir28/enterprise-ai-skills` |
| **Cursor** | Customize → From GitHub Repository → `sruthir28/enterprise-ai-skills` |
| **Gemini CLI** | `gemini extensions install https://github.com/sruthir28/enterprise-ai-skills` |
| **OpenCode and about 70 other agents** | `npx skills add sruthir28/enterprise-ai-skills -a opencode` (replace `opencode` with your agent) |
| **Any other LLM** | Copy the contents of a `skills/<name>/SKILL.md` file into your conversation as context. |

**Tested:** Claude Code (`claude plugin validate`, then a clean install whose copy holds all 16 skills) and the `skills` CLI (it lists all 16 skills). The other rows follow each tool's own documentation and are not tested yet.

`deck-pipeline` also uses `mckinsey-charts` and `mckinsey-critic`, so install the whole plugin. Generating `.pptx` files locally needs Python 3.9+ and `python-pptx` — see [`examples/which-sport-to-pick-up/build.py`](examples/which-sport-to-pick-up/build.py).

</details>

## Try it

```text
Write me a one-page decision memo: should we build this in-house or buy it?
```

<details>
<summary><b>What each skill does, in detail</b></summary>

### Thinking
The McKinsey muscle — frame the problem, commit to an answer, pull the "so what" out of messy inputs.

| Skill | What It Does | Best For |
|-------|-------------|----------|
| [SCPR Framework](skills/scpr-framework/SKILL.md) | Structure arguments using Situation-Complication-Problem-Recommendation | Exec summaries, memos, strategic recs |
| [Issue Tree Builder](skills/issue-tree-builder/SKILL.md) | Break down problems into MECE components | Analysis, case prep, work plans |
| [Hypothesis Tree](skills/hypothesis-tree/SKILL.md) | Commit to a Day-1 answer and design tests that could kill it | Start of any analysis where you'd otherwise "boil the ocean" |
| [Synthesis](skills/synthesis/SKILL.md) | Turn a pile of interviews / transcripts / research into 3 insights with evidence + so-what | After customer interviews, surveys, research dumps |
| [Prioritization](skills/prioritization/SKILL.md) | Score features using RICE, Impact/Effort, Value/Complexity, Weighted Scoring | Roadmap decisions, feature trade-offs |
| [AI Use-Case Scorer](skills/ai-use-case-scorer/SKILL.md) | Score AI use cases on Value × Feasibility × Safety; tier them Do Now / Quarter / Park / Avoid | Personal AI roadmap, "what should I AI-ify next" |
| [Data Insights](skills/data-insights-simple/SKILL.md) | Analyze any dataset and answer key questions in plain English | Quick analysis without being a data scientist |

### Writing
Answer-first, evidence-dense, decision-forcing.

| Skill | What It Does | Best For |
|-------|-------------|----------|
| [Decision Memo Builder](skills/decision-memo-builder/SKILL.md) | 1-page memo that forces a yes/no (context → options → rec → risks → ask) | Leadership decisions, scope cuts, buy/build calls |
| [Top-Down Memo](skills/top-down-memo/SKILL.md) | Answer-first writing using the Minto Pyramid — lead, 3 arguments, evidence | Emails to execs, briefing docs, Slack messages that need to land |
| [Storyline Builder](skills/storyline-builder/SKILL.md) | Build slide narratives where each line = a slide title | Decks, pitch presentations, board updates |

### Meetings & People
Where the politics decide the outcome.

| Skill | What It Does | Best For |
|-------|-------------|----------|
| [Meeting Prep Kit](skills/meeting-prep-kit/SKILL.md) | Pre-read + agenda + talking points + objections for any meeting you're driving | Exec reviews, stakeholder pitches, scope negotiations |
| [Stakeholder Map](skills/stakeholder-map/SKILL.md) | Map the room onto Power/Interest with each person's stance + one move | Cross-functional decisions, reorgs, launches |
| [Workshop Designer](skills/workshop-designer/SKILL.md) | Design a half-day or full-day session that ends with a committed artifact + owners | Offsites, leadership alignment, quarterly planning |

### Decks
Native, editable PowerPoint — no Gamma, no images.

| Skill | What It Does | Best For |
|-------|-------------|----------|
| [McKinsey Charts](skills/mckinsey-charts/SKILL.md) | Three workhorse charts (bar+callout, stacked-over-time, waterfall) as native python-pptx objects | Any chart that needs to look EM-reviewed, not Excel-default |
| [Deck Pipeline](skills/deck-pipeline/SKILL.md) | 4-agent pipeline: Strategist → Builder → Critic → Fixer. Uses Storyline + Charts to produce a critique-proof deck. | Board decks, strategy presentations, any high-stakes slides |

### Agents
| Skill | What It Does | Best For |
|-------|-------------|----------|
| [McKinsey Critic](skills/mckinsey-critic/SKILL.md) | Reviews decks and docs like a McKinsey engagement manager — grades, flags problems, gives top 3 fixes | Quality gate before anything goes to stakeholders |

</details>

<details>
<summary><b>Combine skills for bigger work</b></summary>

Most real work uses 2–3 of these together. Some common stacks:

- **Customer research → memo:** Synthesis → Top-Down Memo (or Decision Memo) → McKinsey Critic
- **Strategic question → recommendation:** Issue Tree → Hypothesis Tree → run the tests → Decision Memo
- **Big decision with politics:** Stakeholder Map → Decision Memo → Meeting Prep Kit (for each 1:1)
- **Board deck** ([full example](examples/which-sport-to-pick-up/)): Issue Tree → Storyline Builder → Charts → Deck Pipeline → McKinsey Critic
- **Offsite or alignment workshop:** Workshop Designer → Meeting Prep Kit (pre-1:1s) → workshop runs → Top-Down Memo (post-send)

</details>

---

Need this adapted for your team? [sru281+build@gmail.com](mailto:sru281+build@gmail.com)

MIT licensed. Built by [Sruthi Chintakunta](https://www.linkedin.com/in/sruthichintakunta/).

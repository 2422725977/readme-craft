---
name: readme-craft
description: Write or rewrite a repository README so it converts readers. Use when creating a new repo, when an existing README is thin, confusing, or stale, when the user asks "what should my README say", "review my README", "make a README", or when a project has no README. Covers archetype selection, the first-screen contract, install/quick start, proof, structure, bilingual and Chinese-first READMEs, and a scoreable rubric derived from 187 top GitHub READMEs.
license: MIT
compatibility: Any repository. Scripts are Python 3.8+ standard library only.
metadata:
  version: 1.0.0
  evidence: 187 READMEs from the all-time, monthly and yearly star leaderboards, plus 30 baseline repos
---

# readme-craft

A README is not documentation and not a description. It is the **25 seconds** a stranger gives
you before deciding whether to scroll, close, or install. Every rule below exists because the
top of the corpus does it and the baseline cohort does not.

## Immediate — do these four things

1. **Classify the archetype** of the repo: `library | cli | app | agent | list | learning`
   (table below). The archetype decides what the first screen must contain.
2. **Run the audit** if a README exists:
   `python3 scripts/readme_audit.py README.md --repo-dir .`
   It prints nine dimension scores and a fix list ordered by lost points. Trust the order.
3. **Pick the mode**:
   - audit score < 70 or structural gaps → **rewrite** (`Workflow A`)
   - no README, or a repo that is one commit old → **generate** (`Workflow B`)
   - the user wants help writing prose, or is mid-draft → **co-write** (`Workflow C`)
4. **Re-audit after writing.** Ship only when the score moved and every `[FILL]` is gone.
   Run `grep -n '\[FILL' README.md` — one leftover placeholder cancels the whole rewrite.

Never write a README from the template alone. The template is a skeleton; the value is in the
positioning sentence, the first command, and the one piece of proof. Nine out of ten mediocre
READMEs have all the sections and none of those three.

## The 8-second contract

The reader's questions arrive in a fixed order. Answer them in this order, and put the answers
above the fold:

| # | Question | Answer with | Corpus fact |
| --- | --- | --- | --- |
| 1 | What is this? | name + one sentence | 56% have a positioning line under the title |
| 2 | Is it for me? | audience in the same sentence | — |
| 3 | Does it work? | badge, screenshot, or real output | 64% centered hero, mean 10 badges |
| 4 | What do I type? | one install command | 86% have an install section |
| 5 | What does it look like when it works? | 5–15 line example + expected output | median first code block: line 101 |
| 6 | What if it breaks / who maintains it? | FAQ, status, license, community | FAQ 22%, license 87% |

If the first screen answers 1–3, the reader scrolls. If it answers 1–5 they install.

## Workflow A — rewrite an existing README

1. **Read the repo, not the README.** `ls`, the package manifest, CI config, `docs/`, the last
   10 issues. You cannot write positioning from marketing words; you need the actual commands,
   the actual boundaries, the actual output.
2. **Audit** and write down the three biggest losses. Read `references/patterns.md` for the
   pattern that fixes each one.
3. **Preserve, then restructure.** Keep every fact that is true: install commands, env vars,
   links, license, version numbers. Never invent a benchmark, a badge that does not resolve, or
   a platform that was never tested.
4. **Rewrite in this order** (each step makes the next one easier):
   1. positioning sentence — subject + audience + change
   2. hero block — title, sentence, 3–5 badges, nav
   3. status banner (preview / deprecated / moved) if it applies
   4. install — one path first, alternatives collapsed
   5. first run — runnable, ends with "you should see …"
   6. proof — GIF, screenshot, or terminal transcript
   7. why/features — bullets with nouns and numbers, or a comparison table
   8. structure — `##` sections in the order the reader asks the questions
   9. FAQ — from the issue tracker, collapsed
   10. docs pointer, contributing, community, license
5. **Cut.** Every sentence that would survive being pasted into another project goes. Every
   "modern / powerful / blazing fast / next-generation" without a measurement goes. Every badge
   that has never been green goes.
6. **Re-audit**, fix the top two remaining losses, stop. A README that scores 82 and reads well
   beats one that scores 95 and reads like a spec.

## Workflow B — create a README for a new repo

1. Generate the skeleton for the archetype:

   ```bash
   python3 scripts/readme_scaffold.py --archetype library --name NAME \
       --tagline "TAGLINE" --owner OWNER --lang zh --install "npm i NAME" -o README.md
   ```

   `--lang zh|en` localizes every heading; `--badges full` adds CI/version/platform.
2. **Fill in this fixed order** (the script also prints it): positioning → install → first run
   → features → proof → license/platform → contributing. Filling in a different order produces
   the classic "everything is here, nothing is said" README.
3. **Write the positioning sentence twice, keep the shorter one.** Constraint: ≤ 20 words,
   names the audience, contains one noun a reader could search for.
4. **Prove the quick start by running it** in a clean directory. If it needs a prerequisite,
   either remove the dependency or state it in one line above the command.
5. Delete every section you have nothing real to put in. An absent FAQ is fine; an FAQ with
   "Q: Is it free? A: Yes" is noise.
6. Audit, then add `LICENSE` and `CONTRIBUTING.md` if the README links them (a 404 link in the
   first screen is worse than no link).

## Workflow C — co-write with the user

When the user is drafting, work in edits, not lectures:

1. Ask for **three facts only**: what it does in one clause, who needs it, one thing it makes
   measurably better. Do not ask for a feature list — that is the part you write.
2. Draft the first screen (hero + positioning + install + first run). Show it. This is 80% of
   the outcome.
3. Draft the body, then hand back a diff-style list of what changed and why, referencing the
   pattern ids in `references/patterns.md`.
4. If the user writes in Chinese, write Chinese; keep commands, identifiers, badge URLs and
   error strings in their original language.

## Archetypes

| Archetype | Tell | First screen must contain | Length | Exemplar |
| --- | --- | --- | --- | --- |
| `library` | importable, has a registry entry | one sentence, install, one import example | 8k–20k chars | react/react |
| `cli` | a binary, flags, `--help` | one command, real terminal output | 4k–15k | openclaw/openclaw |
| `app` | downloads, GUI, releases | screenshot/GIF, download table, 3 steps | 5k–15k | clash-verge-rev |
| `agent` | plugin/skill/MCP, installed into a host | install one-liner, a sample invocation | 4k–12k | morluto/rea, mattpocock/skills |
| `list` | curated links, categories | scope + inclusion bar + TOC | 20k+, unbounded | sindresorhus/awesome |
| `learning` | course/book/notes | cover, read/download links, TOC, audience | 5k–20k | krahets/hello-algo |

Detection heuristics: ≥ 25 `- [entry](url)` lines or "awesome/curated list" → `list`;
course/book/教程/指南/roadmap → `learning`; plugin/skill/MCP/agent → `agent`; CLI/terminal →
`cli`; download/desktop/GUI → `app`; otherwise `library`.

## The rubric (100 points)

`scripts/readme_audit.py` implements exactly this. Scores are relative to the corpus, not
absolute truth: **< 55 D, 55–69 C, 70–84 B, ≥ 85 A**. A good README lands 78–90.

| Dimension | Pts | What earns them |
| --- | --- | --- |
| positioning | 14 | H1, one-liner 20–280 chars, contains a number, bold/centered |
| first screen | 12 | ≥ 2 badges, ≥ 1 image, code or inline command within 40 lines, aligned block |
| quickstart | 18 | install section + a real command ≤ 120 lines + a runnable example; for list/learning: hub link + TOC + audience + contents |
| value | 12 | a features/why section, 3–40 bullets, ≥ 3 numbers, a "why" heading |
| structure | 12 | ≥ 4 `##`, TOC when > 220 lines, no skipped heading levels, a usage section |
| trust | 10 | license named, CI/version badge, platforms/versions, security note |
| craft | 12 | `alt` on every image, no 100+ word walls, no TODO/coming-soon, anchors and relative links resolve |
| community | 6 | contributing entry, a channel, one star CTA |
| freshness | 4 | no placeholders, > 120 words, a status/release signal, deprecation stated if dead |

Penalties: thin content < 150 words (−8), > 15 badges (−3), ≥ 3 long prose walls (−3), a code
project with zero code blocks (−4), mean sentence > 40 words (−2).

Known blind spots of the scorer, do not "fix" them by gaming it:
- react/react scores ~76 because it links its install docs instead of inlining a command — it is
  still a good README.
- Curated lists and books legitimately have no install section; the scorer switches branch by
  archetype.
- Score up on words only if the words are proof.

## Voice

- **Second person, concrete nouns.** Median `you/your/你` count in the corpus is 15. Write
  "you get", "your repo", "你只需要".
- **Sentences under 25 words** (English) and under 30 characters (Chinese). hello-algo averages
  26.7 CJK chars per sentence and it is one of the easiest READMEs in the corpus to read.
- **Every claim has a unit**: ms, MB, routes, platforms, versions, passes. "Fast" has none.
- **Show the alternative** when you claim an advantage: state the baseline you beat.
- **Write the failure mode.** "Only works on Node ≥ 20 because it uses `import.meta.resolve`."
  Readers trust a README that admits a limit far more than one that does not.

## Bilingual

- Default: English body + `README.zh-CN.md` (or the reverse for a Chinese-first project).
- Language switcher in the first 5 lines: current language bold and unlinked, others linked.
- Both files must be true. A Chinese README that lags a year behind the English one is a bug;
  either sync it or drop the switcher.
- Chinese README shape that dominates the corpus: centered emoji H1 → bold one-line proposition
  → badge row → anchor nav → 功能 → 快速开始 → 示例 → 文档 → 贡献 → 许可.
- Do not machine-translate the positioning sentence. Rewrite it for the audience.

## Anti-patterns (all observed in the baseline cohort)

| Anti-pattern | Why it loses | Do instead |
| --- | --- | --- |
| `# Project` + `## Installation` + `pip install x` | no audience, no proof, no reason | positioning + install + expected output |
| Badge wall (> 15) | reads as decoration | 3–5 that resolve to something |
| Screenshot of an empty state, no `alt` | proves nothing, invisible to screen readers | one screenshot of the payoff, captioned |
| Four install paths inline | decision fatigue at the top | one path, alternatives collapsed |
| Feature list of adjectives | unverifiable, unforgettable | numbers, nouns, a comparison table |
| `TODO` / `coming soon` / `待补充` shipped | signals abandonment | delete the section |
| Broken relative links and dead anchors | the first click fails | `--repo-dir` check in the audit |
| "Please star this repo" at the top | begging before value | one CTA at the end, phrased as a reason |
| 40k chars, no TOC | unscrollable | TOC + move depth to a docs site |
| Deprecated repo with no notice | readers waste a day | `[!IMPORTANT]` banner on line 1 |

## Verify before delivering

```bash
python3 scripts/readme_audit.py README.md --repo-dir . --json   # score + stats
grep -n '\[FILL' README.md                                      # must be empty
python3 -c "import re,sys;t=open('README.md').read();print(len(re.findall(r'\]\((https?://[^)]+)\)',t)),'links')"
```

Then read the first 40 lines aloud. If lines 1–10 do not answer "what is it", "who for", and
"what do I type", the score is irrelevant.

## Files

- `references/evidence.md` — the 187-repo measurement: sizes, section coverage, heading
  frequency, language split, and the limits of the data.
- `references/patterns.md` — the 13 patterns with exemplars and the anti-pattern each replaces.
- `references/templates.md` — copy-paste blocks: hero, badges, status banner, language switcher,
  install, transcript, FAQ, comparison table, star history, license, entry format.
- `scripts/readme_audit.py` — nine-dimension score, penalties, prioritized fix list, `--json`.
- `scripts/readme_scaffold.py` — archetype skeleton in zh or en with `[FILL]` markers.
- `data/corpus.json` — per-repo signals for the 187-repo corpus, including the score each README got.
- `evals/cases.md` — six judgment cases (override, stop, generate, translate) plus regression checks.
- `README.md` / `README.zh-CN.md` — the skill's own showcase, written with its own rules and
  scoring 99/99 (the pattern to imitate).
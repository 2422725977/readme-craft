<div align="center">

# readme-craft

**A README workflow measured on the 187 most-starred repos on GitHub — built so a stranger installs instead of leaving.**

[![CI](https://img.shields.io/github/actions/workflow/status/2422725977/readme-craft/ci.yml?style=flat-square)](https://github.com/2422725977/readme-craft/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Corpus](https://img.shields.io/badge/corpus-187%20READMEs-informational?style=flat-square)](references/evidence.md)
[![Python](https://img.shields.io/badge/python-3.8%2B-3776AB?style=flat-square)](#requirements)

**English** · [简体中文](README.zh-CN.md)

[Why](#why-readme-craft) · [Quick start](#quick-start) · [Scoring](#what-it-scores) · [Proof](#proof) · [Patterns](#the-thirteen-patterns) · [Docs](#documentation)

</div>

readme-craft is a skill for coding agents that writes and rewrites repository READMEs. Use it when
you ship a new repo, when a README is thin, confusing, or stale, or when nobody reads the one you
have. It replaces taste with a checklist you can score, and every rule in that checklist was
measured on real leaderboard repos rather than invented.

```bash
git clone https://github.com/2422725977/readme-craft ~/.dsh/skills/readme-craft   # ~10 seconds
```

## Why readme-craft

Most README advice is one person's taste. This one is a measurement:

- **187 READMEs** from the all-time, monthly, and yearly star leaderboards, plus **30 baseline
  repos** at 80–400 stars as a control group.
- The control group has install sections and licenses almost as often as the leaders. What it
  lacks is **proof and structure**: badges (median 0 vs 3–5), images (0 vs 1), a centered hero
  (17% vs 64%), a table of contents (10% vs 48%).
- The leaders put their **first code block at line 101 (median)** — the top of the page is for
  positioning and proof, not code.

So the skill optimises three things, in order: the 8-second first screen, the one command that
works, and the one piece of evidence that it works.

## Quick start

### Install

The repository root **is** the skill directory (`SKILL.md` sits at the top), so any agent that
loads skills from a folder can install it by cloning:

```bash
git clone https://github.com/2422725977/readme-craft ~/.dsh/skills/readme-craft
```

For DeepSeek Harness the path above is the one it scans; for other agents, clone into that agent's
skills directory instead. Nothing else needs installing — the two scripts are Python standard
library only.

### First run

```bash
python3 ~/.dsh/skills/readme-craft/scripts/readme_audit.py README.md --repo-dir .

# generate a skeleton for a new repo (zh or en headings)
python3 ~/.dsh/skills/readme-craft/scripts/readme_scaffold.py --archetype agent \
    --name my-skill --tagline "Turns tickets into tests" --lang en -o README.md
```

You should see a score out of 100, nine dimension bars, and a numbered fix list — then a
`[FILL: …]` skeleton whose placeholders are greppable with `grep -n FILL README.md`.

## What it scores

Nine dimensions, plus penalties for thin content, badge walls, prose walls, and code projects
with no code:

| Dimension | Pts | Earned by |
| --- | --- | --- |
| positioning | 14 | a one-liner that names the audience and carries a number |
| first screen | 12 | 2+ badges, an image, a command within 40 lines |
| quickstart | 18 | one install command, one runnable example, "you should see …" |
| value | 12 | bullets with nouns and numbers, a "why" section |
| structure | 12 | 4+ `##`, TOC past 220 lines, no skipped levels |
| trust | 10 | license, CI/version, platforms, security note |
| craft | 12 | `alt` on images, short sentences, no TODO, working anchors |
| community | 6 | contributing entry, a channel, one star CTA |
| freshness | 4 | status/release signal, deprecation stated if dead |

Grades: **A ≥ 85, B 70–84, C 55–69, D < 55**. A good README lands 78–90.

The score is a checklist, not a verdict, and the skill says so explicitly: react/react scores 76
because it links its install docs on purpose, and shadcn/ui scores 30 because its README
deliberately delegates to its website. `evals/cases.md` encodes the cases where the right move is
to override the score, or to stop entirely.

## Proof

A real rewrite, run on a public repo from the 80–400 star control group
([AFAgarap/cnn-svm](https://github.com/AFAgarap/cnn-svm)), using only facts already in its README:

| | before | after |
| --- | --- | --- |
| score | 63 / C | **85 / A** |
| lines | 132 | 110 |
| positioning | absent | one sentence with audience and the negative result |
| results | prose paragraphs | two tables plus a hardware line |
| first code block | line 21 | line 26 |

The rewrite is **shorter than the original**. That is the normal shape: structure and proof
replace prose, and the word count falls. The full diff lives in the study workspace, not here.

## The thirteen patterns

Condensed from `references/patterns.md`:

1. The first screen carries name + positioning + credibility + next click.
2. One-liner grammar: `<name> is <category> for <audience>. It <change>.`
3. Badge row as a contract: 3–5 that resolve to something.
4. Proof beats prose: a GIF, a dark/light preview, a real terminal transcript.
5. Quick start with one path, three steps, one expected result.
6. A "why" section, ideally a comparison table with axes readers care about.
7. FAQ collapsed in `<details>`, questions copied from the issue tracker.
8. A status banner on anything preview, dead, or moved.
9. Language switcher in the first five lines.
10. Length follows the archetype — lists are long, libraries are not.
11. Community and social proof at the end, once.
12. Tables for anything enumerable.
13. Minimal wins only when it is complete.

## Archetypes

The skill picks one of six shapes before writing: `library`, `cli`, `app`, `agent`, `list`,
`learning`. Each has a different obligation on the first screen — a curated list owes the reader
an inclusion bar, a book owes an audience and a chapter, an agent owes a sample invocation.

## Repository layout

```
SKILL.md                 the skill the agent reads — workflow, rubric, rules
references/evidence.md   the measurement: cohorts, section coverage, limits
references/patterns.md   the 13 patterns, each with an exemplar
references/templates.md  copy-paste blocks: hero, badges, banner, FAQ, license
scripts/readme_audit.py        score a README (9 dimensions, 6 archetypes, --json)
scripts/readme_scaffold.py     emit a skeleton with [FILL] markers, zh or en
data/corpus.json        187 repos: stars, size, headings, badges, score
evals/cases.md           six judgment cases used to regression-test the skill
```

## FAQ

<details>
<summary>Does it work for Chinese READMEs?</summary>

Yes. Chinese repos are 24 of the 187 in the corpus, and the scripts branch on CJK ratio before
measuring sentence length, so a Chinese README is not scored as "long sentences". `--lang zh`
localises every scaffold heading. `README.zh-CN.md` in this repo is itself scored.

</details>

<details>
<summary>Will it make my README longer?</summary>

Usually shorter. The rewrite above dropped 132 lines to 110 while gaining 22 points, because
tables and bullets replace paragraphs. The skill has an explicit "delete" pass before the
"add" pass for this reason.

</details>

<details>
<summary>My README is a deliberate redirect to my docs site. Is a low score a problem?</summary>

No. shadcn/ui does exactly that and scores 30 at 90k+ stars. `evals/cases.md` lists this as a case
where the correct action is to override the score, not to "fix" the README.

</details>

## Requirements

- Python 3.8+ (standard library only, no install step for the scripts)
- Any repository with a README, or none at all

## Documentation

- [Evidence](references/evidence.md) — the measurement, cohort sizes, section coverage, score
  validation, and the limits of the data.
- [Patterns](references/patterns.md) — the 13 patterns with the exemplar behind each, and the
  anti-pattern it replaces.
- [Templates](references/templates.md) — copy-paste blocks: hero, badges, status banner, language
  switcher, install, transcript, FAQ, comparison table, star history, license.
- [Evals](evals/cases.md) — six cases with expected diagnoses, used to check the skill still
  behaves.
- [Corpus data](data/corpus.json) — the 187 rows behind every number above, each with the score it
  received, so the claims are checkable.

## Contributing

Issues and PRs welcome. Before a PR: `python3 scripts/readme_audit.py README.md --repo-dir .` must
not regress, and any new rule needs a corpus number behind it in `references/evidence.md`.

If this saves you a rewrite, a star helps the next person find it.

## License

MIT — see [LICENSE](LICENSE).
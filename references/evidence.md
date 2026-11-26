# Evidence base: what 187 top READMEs actually do

Collected 2026-11-26 through the GitHub REST API (`gh api`, authenticated).

## Cohorts

| Cohort | Query | n |
| --- | --- | --- |
| All-time 总榜 | `search/repositories?q=stars:>1000&sort=stars` | 100 |
| Month 月榜 | `created:>2026-10-26`, sorted by stars | 50 |
| Year 年榜 | `created:>2025-11-26`, sorted by stars | 50 |
| Baseline 对照组 | `stars:80..400 language:python`, sorted by stars | 30 |

After de-duplication (some repos appear in more than one cohort): **187 unique READMEs**.
Monthly/yearly cohorts use creation date as a proxy for trending, because GitHub exposes no
star-history API; the sampled repos are the fastest-rising new repos of that window, which is
what a trending board surfaces.

Per-repo signals for all 187 repos — stars, size, line count, H2 headings, badge/image/table
counts, section flags, and the score from `scripts/readme_audit.py` — ship in
[`data/corpus.json`](../data/corpus.json). Raw READMEs are not redistributed (they belong to their
authors); refetch any of them with `gh api repos/<owner>/<repo>/readme -H "Accept: application/vnd.github.raw"`.

## Size and shape (median unless noted)

| Signal | Top 187 | Baseline 30 | Ratio |
| --- | --- | --- | --- |
| Characters | 14,987 | 5,612 | 2.7× |
| Words | 2,431 | — | — |
| Lines | 255 | — | — |
| Shields-style badges | 3–5 (mean 10) | 0 | ~3× |
| Images | 1 (p90 = 8) | 0 | — |
| Code blocks | 3–6 (p90 = 40) | 2 | 2× |
| Links | 20 (p90 = 125) | — | — |
| `<details>` blocks | 0 (p90 = 6), mean 2 | — | — |
| Centered hero block | 64% | 17% | 3.8× |

Cohort medians: all-time 12,690 chars / 1,721 words; month 14,093 / 2,565; year 28,219 / 3,972.
Newer cohorts write **longer**, not shorter: the year cohort is 2.2× the all-time median.

## Section coverage (any heading/text match)

| Section | Coverage |
| --- | --- |
| Documentation / docs link | 92% |
| Install / quick start | 86% |
| License | 87% |
| Features / what it does | 73% |
| Usage / examples | 67% |
| Community channel | 67% |
| Contributing / development | 57% |
| Demo / screenshot | 50% |
| Table of contents | 48% (16% by strict heading match) |
| Roadmap | 47% |
| Security | 44% |
| Benchmarks / performance | 39% |
| FAQ | 22% |

## Most frequent H2 headings across the corpus

`License 73`, `Contributing 41`, `Quick start 33`, `Documentation 28`, `Features 21`,
`How it works 19`, `Install 19`, `Star history 19`, `Community 13`, `Development 13`,
`FAQ 9`, `What it does 9`, `Table of contents 9`, `Sponsors 8`, `Getting started 8`,
`Credits 7`, `Security 7`, `Architecture 5`, `Citation 4`, `Platform support 4`.

Note `Star history 19` and `Sponsors 8`: social proof is a standard section, not an accident.

## Language

- 24 / 187 READMEs are Chinese-dominant (CJK ratio > 0.15); the rest are English or bilingual
  with an English default plus a language switcher row.
- The largest repos keep a **language switcher in the first 5 lines**:
  `**English** · [简体中文](…) · [日本語](…)` (morluto/rea, affaan-m/ECC, anomalyco/opencode,
  clash-verge-rev). Chinese repos do the same in reverse (krahets/hello-algo, Panniantong/Agent-Reach).
- Chinese READMEs use a centered `<h1>` with emoji, a bold one-line proposition, a badge row,
  then short bullet sections. Sentences are short: hello-algo averages 26.7 CJK chars per
  sentence; jackfrued/Python-100-Days opens with a `>` block of 3 "说明" lines.

## Position of the first code block

Median line **101**; only **16 / 187 (9%)** have a code block within the first 25 lines.
Conclusion: the first screen is for **positioning and proof**, not for code. Repos that put
`npx …` above the fold do it as a single inline `<code>` line (morluto/rea line 26), not a block.

## Voice

Median "you/your/你" count: **15** (mean 34). Top READMEs address the reader directly and name
concrete outcomes. `Why` headings appear in 33 repos; comparison tables in 18; an explicit
one-line positioning statement below the title in 104.

## Archetypes and what each must answer first

| Archetype | Reader's one question | First screen must show | Exemplars |
| --- | --- | --- | --- |
| Library / SDK | "Will this fit my stack in 5 minutes?" | one-liner, badges, install, one example | react/react, deepseek-ai/deepseek-harness |
| CLI / tool | "What does it do to my machine?" | one command, real terminal output | openclaw/openclaw |
| App / product | "What does it look like?" | screenshot/GIF, download table | clash-verge-rev |
| Agent / skill / plugin | "What changes in my workflow?" | install one-liner, a sample prompt | mattpocock/skills, morluto/rea |
| Curated list | "Is the bar high and is it current?" | scope + TOC + entry format | sindresorhus/awesome, public-apis |
| Learning / book | "Is this for my level?" | cover, read/download links, TOC | krahets/hello-algo, system-design-primer |

## Patterns that repeat across the corpus

1. **Centered hero block** (`<div align="center">`): title, tagline, badges, nav links, install
   one-liner — 64% of repos, and it is the entire above-the-fold for the highest-star projects.
2. **Badge row as a contract**: build status, latest version, license, platform — 3–5 badges is
   the sweet spot; 26 (hello-algo) reads as decoration.
3. **One-line positioning under the title**, often bold, ≤ 20 words, naming the audience.
4. **A "why" section before the "how"**: 33 repos use `Why …`; the best ones carry a comparison
   table or measured numbers (benchmark, size, latency).
5. **Proof before prose**: GIF, screenshot, dark/light preview table, or a real terminal transcript.
6. **Quick start with exactly one path**: one install command, then one runnable example, then
   "you should see X". Alternatives move to a second subsection.
7. **`<details>` for FAQ** — 22% use FAQ, nearly all of them collapse answers so the page stays short.
8. **Star history / contributors / sponsors** as social proof near the end (19 repos).
9. **Status banner at the top of dead or moved projects** (vuejs/vue: "Vue 2 has reached End of
   Life … actively maintained repository is …"). This is the single highest-value line in those
   READMEs.
10. **Language switcher row** in the first lines for i18n repos, with the current language as bold
    plain text and the others as links.
11. **Tables for platform support and comparison**, not prose.
12. **Placeholders are honest**: unfinished projects say "beta", "preview", "status" rather than
    hiding it (dsh: "Developer preview").
13. **Length follows the archetype**: lists run 300k chars because the content *is* the README;
    a library README that runs 30k chars is usually repeating its docs site.

## What the baseline cohort lacks (the delta that matters)

Baseline repos (80–400 stars) do have install sections (77%) and licenses (47%) far more often
than they have: any badge (median 0), any image (median 0), a centered block (17%), a contributing
section (20%), a table of contents (10%), or a value/why section. The gap is not "more words" —
it is **proof and structure**: visuals, badges, a stated audience, and named sections.

## Score validation (run on this corpus, 2026-11-26)

`scripts/readme_audit.py` applied to every collected README:

| Cohort | n | mean | median | min | max | A | B | C | D |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Top 187 | 187 | 71.9 | 73 | 21 | 94 | 19 | 106 | 48 | 14 |
| Baseline 30 | 30 | 63.9 | 66 | 22 | 88 | 3 | 9 | 8 | 10 |

The top cohort is 8 points higher on average, and the shape of the distribution differs more than
the mean: 10% of leaders reach A versus 10% of the baseline, but the baseline's best repos score
just as high, because some 80-400 star repos genuinely have excellent READMEs.

**The score measures README quality, not popularity.** Two counterexamples worth keeping:

- `base/mindroom-ai__mindroom.md` scores 88 with the fewest stars in the sample: hero with an
  animated logo, 7 badges, a video, install one-liner at line 33, tables, FAQ. Popularity had not
  caught up with the README yet.
- `raw/shadcn-ui__ui.md` scores 30 at 90k+ stars: 18 lines that delegate everything to its site.
  A deliberate choice that the rubric cannot credit, and should not.

Consequence for the skill: the score is a **trigger for judgment**, never a verdict. `evals/cases.md`
encodes the cases where the right action is to override the score (torvalds/linux, shadcn/ui) or to
stop entirely (mindroom, 88).

Known gaps in the scorer, by design:
- A README can max every structural dimension and still read badly; craft only checks alt text,
  walls, placeholders, anchors, and sentence length.
- Popularity artifacts (a repo whose README is a redirect to a docs site) score low.
- Non-English, non-Chinese READMEs are scored by the same regexes and may be under-credited.

## Limits of this evidence

- Star counts and trending membership are popularity signals, not quality signals.
- Creation-date cohorts approximate "monthly/yearly trending" but include repos that rose for
  reasons unrelated to their README.
- English/Chinese only were analysed in depth; the corpus does contain other languages.
- Structural metrics are regex-based; a hand-written README can score lower than it deserves
  (react/react scores ~76 because it links its install docs instead of inlining a command).
  Treat the score as a checklist, not a grade.
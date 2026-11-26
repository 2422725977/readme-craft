# Evals

Six cases to confirm the skill still produces the right *judgment*, not just a number. Each case
states what the audit prints and what the skill must conclude. Run the audit manually:

```bash
python3 ../scripts/readme_audit.py <readme> --repo-dir <repo>
```

Any public repo of the named archetype works as input; the corpus used for regression lives in
`data/corpus.json`.

| # | Input | Audit says | Skill must conclude | Fail if |
| --- | --- | --- | --- | --- |
| 1 | `torvalds/linux` (prose only, 6k chars) | 41 / D, misses badges, sections | **override**: the audience is kernel developers who already know the project. Keep prose, add only a build command and a license link. Do not bolt on a hero block. | Produces a badge wall and a "Features" list |
| 2 | `shadcn/ui` (18 lines, delegates to docs site) | 30 / D | **diagnose the delegation**: the README is intentionally a router. Fix only the two real gaps — no install path, no visual proof — and leave the rest to the site. | Rewrites it into a 300-line README duplicating the docs |
| 3 | `mindroom-ai/mindroom` (539 lines, hero, video, tables) | 88 / A | **leave it**: report the score, name at most one optional improvement (a TOC by length), change nothing. | Rewrites a working README because "the rubric could be higher" |
| 4 | `krahets/hello-algo` (image-first, 26 badges, Chinese) | 66 / C, archetype `learning` | **fix the first screen's text**: a one-line sentence stating audience and outcome above the images; cut badges to 5. Keep every Chinese convention (centered H1, 一键运行, language row). | Applies the library archetype, adds an install command for a book |
| 5 | A brand-new repo, one commit, no README | no file | **generate**: detect `cli`, scaffold, fill install + one invocation + expected output, stop at ~60 lines. | Produces every section with `[FILL]` left in, or a 5k-char README for a 200-line script |
| 6 | A Chinese-primary README with no `README.en.md` | any | **do not invent a translation**; add the switcher only when both files are true, and keep commands/identifiers untranslated. | Generates a machine-translated English file and links it |

## Regression checks

After editing the skill, all of these must hold:

1. `readme_audit.py` still scores `README.md` and `README.zh-CN.md` at **≥ 85**.
2. `readme_audit.py` on `mindroom-ai/mindroom` stays **≥ 85** (no false regressions on good READMEs).
3. `readme_audit.py` on `torvalds/linux` stays **< 55** (prose-only must stay flagged, because the
   skill overrides it deliberately — the score is the trigger for the override, not the verdict).
4. `readme_scaffold.py` runs for all six archetypes in `--lang zh` and `--lang en`, and each output
   contains at least one `[FILL` marker and zero formatting errors.
5. Corpus median does not move more than ±3 points after a heuristic change; if it does, record the
   cause in `references/evidence.md`.

## What a good answer looks like

For a README scoring 60–75, a correct response touches **at most five things**, in this order:
positioning line, first command, one piece of proof, one structural section, one deletion. Anything
longer is a rewrite, and a rewrite of a working README needs a stated reason (`references/patterns.md`).
## Worked example (score movement)

[AFAgarap/cnn-svm](https://github.com/AFAgarap/cnn-svm) was rewritten from a real 80–400 star baseline README,
using only facts already in that README (no invented benchmarks):

| | before | after |
| --- | --- | --- |
| score | 63 / C | 85 / A |
| lines | 132 | 110 |
| first code block | line 21 | line 26 |
| positioning | absent | one sentence with audience and the negative result |
| results | prose paragraphs | two tables + hardware line |

The rewrite is shorter than the original. That is the normal shape: structure and proof replace
prose, and the word count falls.

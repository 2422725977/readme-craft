# Patterns: what the top READMEs do, and the anti-patterns they avoid

Every pattern below is followed by the exemplar that made it worth writing down.
Numbers come from the 187-repo corpus in `evidence.md`.

## 1. The first screen decides everything

The reader decides in about 8 seconds whether to scroll. The corpus median puts the first
code block at line 101 — so the first screen is not for code, it is for three things:

1. **name + one-line positioning** (what it is, for whom, what changes)
2. **credibility** (badge row, or a screenshot, or a real terminal transcript)
3. **the next click** (nav anchors, install one-liner, download link)

64% of the corpus wrap that in a centered block:

```html
<div align="center">

# name

**one sentence, under 20 words, names the audience**

![CI](…) ![Version](…) ![License](…) ![Platform](…)

[Quick start](#quick-start) · [Features](#features) · [Docs](#docs) · [FAQ](#faq)

</div>
```

**Anti-pattern:** a wall of badges (hello-algo: 26 — reads as decoration), a logo with no
words, or a five-paragraph history of the project before the pitch.

## 2. Positioning sentence: subject + audience + change

The best one-liners share a grammar: `<name> is <category> for <audience>. It <change>.`

- react/react: "React is a JavaScript library for building user interfaces."
- deepseek-ai/deepseek-harness: "an open-source agent harness … built on an
  **everything-is-a-plugin** architecture"
- Panniantong/Agent-Reach: "让 AI Agent 够得着它自己上不去的互联网" (bold proposition, one line)
- morluto/rea: "Reverse engineer anything …" then a scannable capability list

If the sentence can be moved to another project unchanged, it is not a positioning sentence.
Banned without evidence: "modern", "blazing fast", "next-generation", "powerful", "seamless".

**Anti-pattern:** starting with "This repository contains…", or with a table of contents,
or with the project's philosophy.

## 3. Badge row = a contract, 3–5 badges

Median 3–5, mean 10. The useful set, in order: build/CI → latest version → license → platform(s)
→ coverage. Everything else (PRs welcome, made-with, "awesome") is decoration.

**Anti-pattern:** badges that are never green (broken CI badge is worse than no badge), or a
badge for a package that does not exist on the registry yet.

## 4. Proof beats prose

Ranked by how much they buy you per pixel:

1. **A GIF of the thing working** (openclaw/openclaw, clash-verge-rev)
2. **A dark/light preview table** — two rows, same UI, resolves the theme complaint before it exists
3. **A real terminal transcript** with a `$ ` prompt and actual output
4. **A screenshot with the one panel that matters** annotated
5. **A benchmark table** with the hardware and the baseline named

**Anti-pattern:** a screenshot of an empty state, or an image with no `alt` (50% of the corpus
still does this — it is free accessibility and free SEO).

## 5. Quick start: one path, three steps, one expected result

```
### Install
<one copy-pasteable command>

### First run
<5–15 line example>

You should see `<exact output>`.
```

The "you should see" line is what separates a quick start from a wish. repos that skip it leave
the reader unsure whether it worked.

**Anti-pattern:** four alternative install paths (docker, from source, pip, uv) before the
simplest one; or an example that needs three unstated prerequisites.

## 6. A "why" section, ideally with a table

33 repos use a `Why …` heading. The strong ones answer "why not the obvious alternative" in a
comparison table with axes the reader already cares about (startup time, bundle size, license,
offline support, language coverage).

mattpocock/skills goes further: four numbered problems, each quoting a book and pairing
**Problem** with **Fix** — positioning by naming the pain, not the feature.

**Anti-pattern:** a feature list where every item is an adjective (`Fast`, `Secure`, `Scalable`).

## 7. FAQ as collapsed `<details>`

22% have an FAQ; the good ones collapse each answer so the page stays scannable:

```html
<details>
<summary><strong>Does it work offline?</strong></summary>

Yes. Nothing leaves the machine; models are cached in `~/.cache/…`.

</details>
```

The questions to include are the ones already in the issue tracker, verbatim.

## 8. Status banner for anything not finished, dead, or moved

vuejs/vue puts the end-of-life notice at the very top with a link to the maintained repo. dsh
labels itself "Developer preview". Both save the reader from a wasted hour.

**Anti-pattern:** silently abandoned repos with a 2021 badge row. If it is archived, say so in
line 1.

## 9. Language switcher in the first five lines

`**English** · [简体中文](README.zh-CN.md) · [日本語](…)` — current language bold and unlinked,
the rest linked. 24/187 are Chinese-dominant; the bilingual ones all use this row.

**Anti-pattern:** two full READMEs inlined into one file.

## 10. Length follows the archetype

- Curated list: the README *is* the product (public-apis ~300k chars) — length is fine, but it
  needs a TOC, a stated inclusion bar, and a contribution rule.
- Library: 8k–20k chars. Beyond that you are duplicating a docs site — link it instead.
- Agent/skill: 4k–12k chars, dominated by install + a sample invocation + a capability table.
- Learning: cover + links + TOC + one sample chapter; the teaching lives elsewhere.

**Anti-pattern:** a 40k-char README with no TOC, or a 40-line README for a project with a CLI,
config, and three integrations (the reader leaves for the docs site and never comes back).

## 11. Community and social proof at the end, once

Order that works: Docs → FAQ → Contributing → Community channel → Star history → License.
Star-history charts appear in 19 repos; sponsors in 8. One star CTA, at the end, phrased as a
reason ("a star helps others find it"), never as a demand.

**Anti-pattern:** "Please give me a star!!!" at the top, repeated in three places.

## 12. Tables instead of prose for anything enumerable

Platform support, comparison, configuration options, CLI flags, skill inventory. Tables survive
translation, scanning, and grep.

**Anti-pattern:** a paragraph listing supported platforms separated by commas.

## 13. Minimal can win, but only when it is complete

deepseek-ai/deepseek-harness (2.7k chars, no badges) and torvalds/linux (plain prose) are both
top-tier. They work because a known-audience project can skip the sell and go straight to
install + architecture + license. Do not copy the length; copy the completeness.

For an unknown project, minimal usually reads as abandoned — the corpus shows the gap is proof
and structure, not word count.
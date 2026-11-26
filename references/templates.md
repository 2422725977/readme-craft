# Copy-paste blocks

Replace `NAME`, `OWNER`, `ORG`, `TAGLINE`, `[FILL: …]`. Everything here is markdown that renders
on GitHub without extensions.

## Hero block

```html
<div align="center">

# NAME

**TAGLINE**

[![CI](https://img.shields.io/github/actions/workflow/status/OWNER/NAME/ci.yml?style=flat-square)](https://github.com/OWNER/NAME/actions)
[![Version](https://img.shields.io/github/v/release/OWNER/NAME?style=flat-square)](https://github.com/OWNER/NAME/releases)
[![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-4493F8?style=flat-square)](#requirements)

[Quick start](#quick-start) · [Features](#features) · [Docs](#documentation) · [FAQ](#faq)

</div>
```

For badge slugs note `%20` = space, `%7C` = `|`, `--` = `-` in values.

## Logo + wordmark (when a logo exists)

```html
<div align="center">
  <img src="docs/logo.svg" alt="NAME" height="72">
  <h1>NAME</h1>
  <p><b>TAGLINE</b></p>
</div>
```

## Language switcher

```markdown
**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)
```

Reverse for a Chinese-first repo: `**简体中文** · [English](README.en.md)`.

## Status banner (top of file, before the hero)

```markdown
> [!IMPORTANT]
> **Vue 2 has reached End of Life.** The actively maintained repository is
> [vuejs/core](https://github.com/vuejs/core). See the [migration guide](…).
```

GitHub renders `> [!IMPORTANT]`, `> [!NOTE]`, `> [!WARNING]` as callouts — use `[!WARNING]`
for deprecation, `[!NOTE]` for a preview label.

## Install block

````markdown
```bash
brew install OWNER/tap/NAME          # macOS / Linux
winget install OWNER.NAME           # Windows
```
````

One path first, alternatives in a collapsed block:

````markdown
<details>
<summary>Other install methods</summary>

```bash
cargo install NAME
docker run --rm -it OWNER/NAME
```

</details>
````

## Terminal transcript (proof of work)

````markdown
```console
$ NAME scan ./site
✓ 42 routes
✓ 3 broken links  → docs/index.md:12, docs/api.md:88
done in 0.8s
```
````

## Example with an expected result

````markdown
```python
from fsrouter import Router

router = Router("routes")

@router.get("/users/{id}")
def user(id: str):
    return {"id": id}

router.serve(port=3000)   # GET localhost:3000/users/42 → {"id": "42"}
```

You should see `Listening on http://localhost:3000` and one line per request.
````

## Collapsed quick start (multi-agent / multi-platform repos)

````markdown
<details>
<summary><strong>Claude Code</strong></summary>

```bash
/plugin marketplace add OWNER/NAME
/plugin install NAME
```

</details>

<details>
<summary><strong>Cursor / Codex / others</strong></summary>

```bash
npx NAME setup
```

</details>
````

## Feature list that is not adjectives

```markdown
- **Zero-config routing** — files under `routes/` become endpoints; no registry file.
- **0.8 s cold start** on a 500-route app (Bun 1.2, M2 Air) — see [benchmarks](docs/bench.md).
- **Type-safe params** — `/users/{id}` yields `id: string`, checked at build time.
- **Runs offline** — the only network call is the optional update check.
```

## Comparison table

```markdown
| | NAME | Alternative A | Alternative B |
| --- | --- | --- | --- |
| Cold start | 0.8 s | 3.1 s | 2.4 s |
| Config file | none | `a.yml` | `b.json` |
| Offline | yes | no | partial |
| License | MIT | Apache-2.0 | GPL-3.0 |
```

## FAQ

```markdown
<details>
<summary><strong>Does it send any data over the network?</strong></summary>

No. Everything is local; the only request is the optional update check, disabled with
`--no-update-check`.

</details>
```

## Docs pointer (not a docs dump)

```markdown
## Documentation

- [Getting started](https://…/start) — install to first result in ten minutes
- [API reference](https://…/api) — every function, with signatures
- [Recipes](https://…/recipes) — the ten things people actually build
- [Upgrading](https://…/migrate) — breaking changes per major
```

## Dark/light preview

```markdown
| Dark | Light |
| --- | --- |
| <img src="docs/dark.png" alt="dark theme" width="400"> | <img src="docs/light.png" alt="light theme" width="400"> |
```

## Contributing (short, then link)

```markdown
## Contributing

Issues and PRs are welcome. Before a PR: `pnpm install && pnpm test`, and read
[CONTRIBUTING.md](CONTRIBUTING.md). For anything larger than a bug fix, open an issue first.
```

## Community

```markdown
## Community

- [GitHub Discussions](https://github.com/OWNER/NAME/discussions) — questions and ideas
- [Discord](https://discord.gg/…) — real-time help
```

## Star history (social proof)

```markdown
## Star history

<a href="https://star-history.com/#OWNER/NAME&Date">
  <img src="https://api.star-history.com/svg?repos=OWNER/NAME&type=Date" alt="star history" width="600">
</a>
```

## License

```markdown
## License

MIT — see [LICENSE](LICENSE). Commercial use is fine; attribution required.
```

For a split license say which part: "Core is MIT; the `enterprise/` directory is under the
Business Source License 1.1."

## Requirements table

```markdown
## Requirements

| | Minimum | Recommended |
| --- | --- | --- |
| Node | 20.19 | 22 LTS |
| OS | macOS 13, Windows 10, Ubuntu 22.04 | latest |
| Disk | 200 MB | 1 GB (model cache) |
```

## Curated-list entry format

```markdown
- [project-name](https://github.com/OWNER/NAME) — one line: what it is, why it belongs here.
```

State the bar above the list: "Every entry must be actively maintained (commit in the last 12
months), have a working install path, and not duplicate an existing entry."

## Learning/book front matter

```markdown
<div align="center">

# Title

**One line: what the reader can do after finishing**

[Read online](https://…) · [PDF / EPUB](https://…/releases) · [简体中文](README.zh.md)

</div>

适合：会写 Python、但没系统学过算法的读者。读完能独立完成中等难度的面试题。
```

## Bad-block / empty-state screenshot caption

If the screenshot needs explaining, caption it:

```markdown
![The router panel after saving routes](docs/router.png)
```

`alt` describes the content, the caption describes the moment.
#!/usr/bin/env python3
"""Emit a README skeleton in the shape that the top GitHub repos actually use.

Usage:
  python3 readme_scaffold.py --archetype library --name fsrouter \
      --tagline "Type-safe file routing for Bun" --owner yourname
  python3 readme_scaffold.py --archetype agent --lang zh --name dsh-foo \
      --tagline "让 agent 自动读日志的 DSH 插件" -o README.md

Placeholders are written as [FILL: ...] so they are greppable, and a fill order
is printed to stderr. No network, no dependencies.
"""

import argparse
import sys

BADGES = {
    "full": """[![CI](https://img.shields.io/github/actions/workflow/status/{owner}/{name}/ci.yml?style=flat-square)](https://github.com/{owner}/{name}/actions)
[![Version](https://img.shields.io/github/v/release/{owner}/{name}?style=flat-square)](https://github.com/{owner}/{name}/releases)
[![License](https://img.shields.io/badge/license-{license}-blue?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-{platform}-4493F8?style=flat-square)](#requirements)""",
    "minimal": """[![License](https://img.shields.io/badge/license-{license}-blue?style=flat-square)](LICENSE)
[![Version](https://img.shields.io/github/v/release/{owner}/{name}?style=flat-square)](https://github.com/{owner}/{name}/releases)""",
}

EN = {
    "nav": "[Quick start](#quick-start) · [Features](#features) · [Docs](#documentation) · [FAQ](#faq)",
    "pitch": """{name} is [FILL: what it is, one clause] for [FILL: who]. It [FILL: the change it causes,
with one number if you have one].""",
    "intro_list": """[FILL: one sentence stating what this list contains and the bar an entry must clear].""",
    "quickstart": "## Quick start",
    "install": "### Install",
    "run": "### First run",
    "expect": "You should see `[FILL: expected output]`.",
    "features": "## Features",
    "why": "## Why {name}",
    "usage": "## Usage",
    "config": "## Configuration",
    "platform": "## Requirements",
    "docs": "## Documentation",
    "faq": "## FAQ",
    "contrib": "## Contributing",
    "license": "## License",
    "star": "If {name} saves you time, a star helps others find it.",
    "status": "> **Status:** [FILL: vX.Y / beta / maintained] · [FILL: last release date]",
}

ZH = {
    "nav": "[快速开始](#快速开始) · [功能](#功能) · [文档](#文档) · [常见问题](#常见问题)",
    "pitch": """{name} 是 [FILL: 它是什么，一个短语]，给 [FILL: 谁用]。它 [FILL: 带来什么改变，
有数字就写数字]。""",
    "intro_list": """[FILL: 一句话说明这份清单收录什么、收录标准是什么]。""",
    "quickstart": "## 快速开始",
    "install": "### 安装",
    "run": "### 跑通第一个例子",
    "expect": "你应该看到 `[FILL: 预期输出]`。",
    "features": "## 功能",
    "why": "## 为什么用 {name}",
    "usage": "## 用法",
    "config": "## 配置",
    "platform": "## 环境要求",
    "docs": "## 文档",
    "faq": "## 常见问题",
    "contrib": "## 参与贡献",
    "license": "## 许可证",
    "star": "如果 {name} 帮你省了时间，点个 star 能让更多人看到它。",
    "status": "> **状态：** [FILL: vX.Y / beta / 维护中] · [FILL: 最近发布日期]",
}

SEC = {
    "en": {
        "features": "## Features", "what": "## What it does", "install_h": "## Install",
        "three": "## Three commands to start", "download": "## Download",
        "steps": "## Start in three steps", "cando": "## What you can do",
        "how": "## How it works", "privacy": "## Privacy and network use",
        "use": "## Use it", "inside": "## What is inside", "update": "## Update and remove",
        "community": "## Community", "contents": "## Contents",
        "belongs": "## What belongs here", "who": "## Who this is for",
        "read": "## Read it", "howto": "## How to use it", "example": "## Example",
        "alt": "## Why not [FILL: the obvious alternative]",
        "run_h": "### First run", "install_sub": "### Install",
        "tbl_opt": "| Option | Default | What it does |", "tbl_row": "| `[FILL]` | `[FILL]` | [FILL] |",
        "status_note": "<!-- delete this line if you do not want to show status -->",
    },
    "zh": {
        "features": "## 功能特性", "what": "## 它能做什么", "install_h": "## 安装",
        "three": "## 三条命令上手", "download": "## 下载",
        "steps": "## 三步开始", "cando": "## 你可以用它做什么",
        "how": "## 工作原理", "privacy": "## 隐私与网络访问",
        "use": "## 怎么用", "inside": "## 里面有什么", "update": "## 更新与卸载",
        "community": "## 社区", "contents": "## 目录",
        "belongs": "## 收录标准", "who": "## 适合谁读",
        "read": "## 阅读与下载", "howto": "## 怎么用这本书", "example": "## 示例",
        "alt": "## 和 [FILL: 常见替代品] 有什么不同",
        "run_h": "### 跑通第一个例子", "install_sub": "### 安装",
        "tbl_opt": "| 选项 | 默认值 | 作用 |", "tbl_row": "| `[FILL]` | `[FILL]` | [FILL] |",
        "status_note": "<!-- 不想暴露未完成状态就删掉这一行 -->",
    },
}

COMMON_TOP = """<div align="center">

# {name}

**{tagline}**

{badges}

{nav}

</div>

{status}

{pitch}

"""

TEMPLATES = {
    "library": """{top}{s_features}

- **[FILL: capability]** — [FILL: what the user gets, with a number or a concrete noun]
- **[FILL: capability]** — [FILL: ...]
- **[FILL: capability]** — [FILL: ...]

{quickstart}

{s_install_sub}

```bash
{install_cmd}
```

{s_run_h}

```{lang_tag}
[FILL: smallest complete example — 5 to 15 lines, copy-paste runnable]
```

{expect}

{usage}

```{lang_tag}
[FILL: the one API call people will use most; annotate each argument in a comment]
```

{config}

{s_tbl_opt}
| --- | --- | --- |
{s_tbl_row}

{platform}

- [FILL: runtime + minimum version]
- [FILL: OS / platform support]

{docs}

- [FILL: link to guides] — [FILL: what it covers]
- [FILL: link to API reference]

{faq}

<details>
<summary><strong>[FILL: the question everyone asks]</strong></summary>

[FILL: answer in two sentences]

</details>

{contrib}

[FILL: how to report a bug, how to run tests locally]

{star}

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
    "cli": """{top}{s_install_h}

```bash
{install_cmd}
```

{s_three}

```bash
[FILL: the command people run first]     # [FILL: what it does]
[FILL: the second command]               # [FILL: what it does]
[FILL: the third]                        # [FILL: what it does]
```

A real run looks like this:

```console
$ [FILL: command]
[FILL: paste actual output — this is the proof]
```

{s_what}

- **[FILL: job to be done]** — [FILL: the result, with a number]
- **[FILL: job to be done]** — [FILL: ...]

{s_alt}

| | {name} | [FILL: alternative] |
| --- | --- | --- |
| [FILL: axis] | [FILL] | [FILL] |
| [FILL: axis] | [FILL] | [FILL] |

{config}

```toml
[FILL: smallest useful config]
```

{platform}

{docs}

{faq}

The one that matters most:

<details>
<summary><strong>[FILL: install or permission problem]</strong></summary>

[FILL: exact fix]

</details>

{contrib}

{star}

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
    "app": """{top}![{name} screenshot]([FILL: docs/screenshot.png])

{s_download}

| Platform | Get it |
| --- | --- |
| macOS | [FILL: release link] |
| Windows | [FILL: release link] |
| Linux | [FILL: release link] |

{s_steps}

1. [FILL: install / unzip]
2. [FILL: first action inside the app]
3. [FILL: the result the user sees]

{s_cando}

- **[FILL: task]** — [FILL: outcome]
- **[FILL: task]** — [FILL: outcome]
- **[FILL: task]** — [FILL: outcome]

{s_how}

[FILL: two or three sentences, then one diagram or GIF]

{s_privacy}

- [FILL: what leaves the machine, or state clearly that nothing does]
- [FILL: where data is stored]

{platform}

{faq}

{contrib}

{star}

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
    "agent": """{top}{s_what}

[FILL: two sentences. What the agent/plugin/skill changes in the user's workflow.]

- **[FILL: trigger]** → [FILL: what happens]
- **[FILL: trigger]** → [FILL: what happens]

{s_install_h}

```bash
[FILL: one-line install, e.g. npx ... setup / plugin install ...]
```

Then restart your agent.

{s_use}

Say this:

```text
[FILL: a prompt that exercises the skill, written the way a user would say it]
```

[FILL: what the agent does next, in two sentences.]

{s_inside}

| Component | Purpose |
| --- | --- |
| `[FILL: skills/...]` | [FILL] |
| `[FILL: scripts/...]` | [FILL] |

{s_how}

[FILL: the loop or pipeline, 3 to 5 steps]

{s_update}

```bash
[FILL: update command]
[FILL: uninstall command]
```

{faq}

{contrib}

{s_community}

[FILL: where to ask questions — Discord / Discussions / issues]

{star}

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
    "list": """{top}{s_contents}

- [FILL: category](#category)
- [FILL: category](#category)
- [FILL: category](#category)

## [FILL: Category]

- [name](https://[FILL]) — [FILL: one line, what it is and why it is here]
- [name](https://[FILL]) — [FILL]

{s_belongs}

- [FILL: inclusion rule 1]
- [FILL: inclusion rule 2 — the exclusion that keeps the list useful]

## Contributing

[FILL: exact PR rules — entry format, one item per PR, link must be live]

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
    "learning": """{top}{s_who}

[FILL: prerequisite, and the outcome after finishing]

{s_read}

- Online: [FILL: site link]
- Download: [FILL: PDF / EPUB / release link]

{s_contents}

- [FILL: chapter 1](#chapter-1)
- [FILL: chapter 2](#chapter-2)
- [FILL: chapter 3](#chapter-3)

{s_howto}

1. [FILL: read a chapter]
2. [FILL: run the example]
3. [FILL: do the exercise]

{s_example}

```{lang_tag}
[FILL: one runnable snippet that shows the teaching style]
```

{contrib}

{star}

{license}

[FILL: license name] — see [LICENSE](LICENSE).
""",
}

FILL_ORDER = [
    "第一段定位：它是什么 + 给谁 + 带来什么（带一个数字）",
    "安装命令：能直接复制并成功执行的那一条",
    "第一个例子：5–15 行，跑得出可见结果",
    "3–6 条功能要点：每条一个具体名词或数字",
    "截图/GIF 或真实终端输出（一张就够，放在首屏）",
    "许可证名 + 支持平台/最低版本",
    "贡献入口与一个交流渠道",
]


def build(a):
    t = EN if a.lang == "en" else ZH
    if a.lang == "en":
        brand = a.tagline
    else:
        brand = a.tagline
    badges = BADGES[a.badges].format(
        owner=a.owner or "[FILL: owner]", name=a.name,
        license=a.license, platform=a.platform.replace(", ", "%20%7C%20"),
    )
    top = COMMON_TOP.format(
        name=a.name, tagline=brand, badges=badges, nav=t["nav"],
        status=SEC[a.lang]["status_note"] + "\n" + t["status"],
        pitch=(t["intro_list"] if a.archetype == "list" else t["pitch"]).format(name=a.name),
    )
    sec = SEC[a.lang]
    body = TEMPLATES[a.archetype].format(
        **{("s_" + k): v for k, v in sec.items()},
        top=top, name=a.name, quickstart=t["quickstart"], install=t["install"],
        run=t["run"], expect=t["expect"], usage=t["usage"], features=t["features"],
        why=t["why"], config=t["config"], platform=t["platform"], docs=t["docs"],
        faq=t["faq"], contrib=t["contrib"], license=t["license"], star=t["star"],
        lang_tag=a.code_lang, install_cmd=a.install or "[FILL: install command]",
    )
    return body


def main():
    ap = argparse.ArgumentParser(description="Emit a README skeleton for a given repo archetype.")
    ap.add_argument("--archetype", required=True,
                    choices=["library", "cli", "app", "agent", "list", "learning"])
    ap.add_argument("--name", required=True)
    ap.add_argument("--tagline", default="[FILL: one line, under 60 chars]")
    ap.add_argument("--owner", default="")
    ap.add_argument("--install", default="")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    ap.add_argument("--code-lang", default="bash")
    ap.add_argument("--license", default="MIT")
    ap.add_argument("--platform", default="macOS, Linux, Windows")
    ap.add_argument("--badges", default="minimal", choices=["minimal", "full"])
    ap.add_argument("-o", "--out", default=None)
    a = ap.parse_args()

    text = build(a)
    if a.out:
        open(a.out, "w").write(text)
        print(f"wrote {a.out}")
    else:
        print(text)
    print("\nfill in this order:", file=sys.stderr)
    for i, s in enumerate(FILL_ORDER, 1):
        print(f"  {i}. {s}", file=sys.stderr)


if __name__ == "__main__":
    main()
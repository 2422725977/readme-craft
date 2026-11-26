#!/usr/bin/env python3
"""Score a README against the readme-craft rubric and print prioritized fixes.

Usage:
  python3 readme_audit.py README.md
  python3 readme_audit.py README.md --repo-dir . --json
  python3 readme_audit.py README.md --archetype list
  cat README.md | python3 readme_audit.py -

Archetypes: library | cli | app | agent | list | learning (default: auto).
No network, no dependencies. Always exits 0; the score is the output.
"""

import argparse
import json
import os
import re
import sys

INSTALL = re.compile(
    r"\b(npm (i|install)|pnpm (add|i|install)|yarn (add|dlx)|bun (add|i|x)|"
    r"pip3? install|uv (add|pip install|tool install)|poetry add|conda install|"
    r"cargo (add|install)|go (get|install)|brew (install|tap)|apt(-get)? install|"
    r"docker (run|pull|compose)|git clone|npx |uvx |make install|"
    r"gem install|composer require|dotnet add|"
    r"winget install|scoop install|choco install|"
    r"curl .*\| *(ba)?sh|iwr .*\| *iex)",
    re.I,
)
BADGE = re.compile(
    r"img\.shields\.io|badge\.fury|badgen\.net|badge/|travis-ci|"
    r"github/actions/workflow/status|codecov\.io|coveralls|"
    r"star-history|trendshift|skills\.sh/b/",
    re.I,
)
IMG_MD = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)")
IMG_HTML = re.compile(r"<img\b[^>]*>", re.I)
ALT_HTML = re.compile(r"\balt\s*=\s*[\"']([^\"']*)[\"']", re.I)
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)")
FENCE = re.compile(r"^```(\w*)", re.M)
HEAD = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
PLACEHOLDER = re.compile(
    r"\b(TODO|TBD|lorem ipsum|coming soon|under construction|待补充|占位|敬请期待)\b", re.I
)
CJK = re.compile(r"[\u4e00-\u9fff]")

SECTIONS = {
    "install": r"(install|installation|quick ?start|get started|getting started|setup|"
               r"requirements|prerequisites|安装|快速开始|开始使用|上手|部署|下载)",
    "usage": r"(usage|how to use|example|examples|walkthrough|用法|使用|示例|教程)",
    "value": r"(features?|highlights|why|what it does|what it is|capabilities|"
             r"功能|特性|亮点|是什么|为什么)",
    "license": r"(licen[cs]e|许可|协议|版权)",
}


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def gh_slug(title):
    s = title.strip().lower()
    s = re.sub(r"[`*_~\[\]()!\"':;,.?/\\<>|#={}]", "", s)
    return re.sub(r"\s+", "-", s)


def paragraphs(text):
    """Long prose blocks only: bullets, tables, code and headings are dropped."""
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    body = re.sub(r"<[^>]+>", "", body)
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
    body = re.sub(r"^#{1,6}.*$", "", body, flags=re.M)
    out = []
    for p in re.split(r"\n\s*\n", body):
        p = p.strip()
        lines = [l for l in p.split("\n") if l.strip()]
        if lines and sum(1 for l in lines if re.match(r"\s*([-*+]|\d+\.)\s", l)) >= len(lines) * 0.5:
            continue  # a list, not a wall of text
        if p.startswith("|") or p.startswith(">"):
            continue
        if len(re.sub(r"\s", "", p)) > 30:
            out.append(re.sub(r"\s+", " ", p))
    return out


def sentence_metrics(text):
    plain = re.sub(r"```.*?```", "", text, flags=re.S)
    plain = re.sub(r"<[^>]+>", "", plain)
    plain = re.sub(r"^#{1,6}.*$", "", plain, flags=re.M)
    total = len(re.findall(r"[A-Za-z0-9_]+", plain)) + len(CJK.findall(plain))
    cjk_ratio = len(CJK.findall(plain)) / max(total, 1)
    if cjk_ratio > 0.06:
        parts = [p for p in re.split(r"[。！？\n]+", plain) if len(CJK.findall(p)) > 3]
        unit = "chars"
        lens = [len(CJK.findall(p)) for p in parts]
    else:
        parts = [p for p in re.split(r"(?<=[.!?])\s+|\n+", plain) if len(p.split()) > 3]
        unit = "words"
        lens = [len(p.split()) for p in parts]
    return (sum(lens) / len(lens) if lens else 0), len(parts), unit, round(cjk_ratio, 3)


def detect_archetype(text, h2):
    low = text.lower()
    entry_lines = len(re.findall(r"^\s*[-*]\s+\[[^\]]+\]\(", text, re.M))
    title = (h2[0] if h2 else "") + low[:400]
    if entry_lines >= 25 or "awesome" in low[:600] or re.search(r"curated list|资源列表|合集", low[:1200]):
        return "list"
    if re.search(r"(course|book|tutorial series|roadmap|handbook|curriculum|"
                 r"read online|ebook|教程|课程|手册|笔记|指南|路线图|电子书|书籍|图解)", low[:3000]):
        return "learning"
    if re.search(r"\b(mcp server|plugin|skill pack|agent skills?|claude code|"
                 r"coding agent|插件|技能包)\b", low[:1500]):
        return "agent"
    if re.search(r"\b(cli|command[- ]line|terminal tool|shell)\b", low[:1500]):
        return "cli"
    if re.search(r"\b(download|installer|desktop app|mobile app|gui|"
                 r"下载|客户端|桌面端)\b", low[:1500]):
        return "app"
    return "library"


def audit(path, repo_dir=None, archetype="auto"):
    text = strip_comments(open(path, encoding="utf-8", errors="replace").read())
    lines = text.split("\n")
    head = "\n".join(lines[:45])

    heads = [(len(m.group(1)), m.group(2)) for m in HEAD.finditer(text)]
    h1 = [t for lv, t in heads if lv == 1]
    h2 = [t for lv, t in heads if lv == 2]
    h2_plain = [re.sub(r"[`*_\[\]()]", "", t).strip() for t in h2]
    if archetype == "auto":
        archetype = detect_archetype(text, h2_plain)

    badges_head = len(BADGE.findall(head))
    badges = badges_head or len(BADGE.findall(text))
    md_imgs = IMG_MD.findall(text)
    html_imgs = IMG_HTML.findall(text)
    missing_alt = sum(1 for a, _ in md_imgs if not a.strip())
    missing_alt += sum(1 for tag in html_imgs if not ALT_HTML.search(tag))
    images = len(md_imgs) + len(html_imgs)

    fences = FENCE.findall(text)
    code_blocks = len(fences)
    block_langs = sorted({f.lower() for f in fences if f})

    install_hit = bool(INSTALL.search(text))
    first_fence = next((i for i, l in enumerate(lines) if l.strip().startswith("```")), 10 ** 6)
    first_install = next((i for i, l in enumerate(lines) if INSTALL.search(l)), 10 ** 6)

    paras = paragraphs(text)
    oneliner = ""
    for p in paras:
        if 12 <= len(p) <= 280:
            oneliner = p
            break
    long_paras = sum(1 for p in paras if len(p.split()) > 120 and not CJK.search(p)) + \
                 sum(1 for p in paras if CJK.search(p) and len(CJK.findall(p)) > 320)

    mid, nsent, unit, cjk_ratio = sentence_metrics(text)
    bullets = len(re.findall(r"^\s*[-*]\s+\S", text, re.M))
    entry_lines = len(re.findall(r"^\s*[-*]\s+\[[^\]]+\]\(", text, re.M))

    sec = {k: bool(re.search(v, text, re.I)) for k, v in SECTIONS.items()}
    has_ci = bool(re.search(r"actions/workflow/status|travis-ci|circleci|"
                            r"gitlab.*badge|codecov|coveralls", text, re.I))
    has_center = bool(re.search(r"align=[\"']center|text-align:\s*center", head, re.I))
    toc_needed = len(lines) > 220
    anchor_links = re.findall(r"\[[^\]]+\]\(#[^)]+\)", text)
    has_toc = bool(
        re.search(r"table of contents|^#+\s*contents|^#+\s*目录|^#+\s*內容", text, re.I | re.M)
        or len(anchor_links) >= 3
    )
    anchor_targets = {gh_slug(t) for _, t in heads}
    toc_links = re.findall(r"\[[^\]]+\]\(#([^)]+)\)", text)
    broken_anchors = [a for a in toc_links if a.strip().lower() not in anchor_targets]
    skip_level = any(heads[i + 1][0] > lv + 1 for i, (lv, _) in enumerate(heads[:-1]))
    placeholder_hits = []
    for line in text.split("\n"):
        if line.lstrip().startswith("|"):  # table rows describe rules, they are not punch-list items
            continue
        placeholder_hits += PLACEHOLDER.findall(line)
    placeholders = placeholder_hits

    links = LINK.findall(text)
    rel = [u for u in links if not re.match(r"https?:|mailto:|#", u)]
    broken_rel = []
    if repo_dir:
        for u in rel:
            target = u.split("#")[0].split("?")[0]
            if target and not os.path.exists(os.path.join(repo_dir, target.lstrip("./"))):
                broken_rel.append(target)

    license_mention = bool(re.search(r"(MIT|Apache|GPL|BSD|ISC|MPL|CC[- ]BY|"
                                     r"Unlicense|proprietary|licen[cs]e|许可|协议)", text, re.I))
    stars_cta = len(re.findall(r"⭐|give (it|us) a star|\bstar (this|the) repo|"
                               r"点个\s*star|star 支持|加个星", text, re.I))
    contrib = bool(re.search(r"^#+\s*.*(contribut|development|build from source|贡献|开发)",
                             text, re.I | re.M))
    hub = bool(re.search(r"(website|read online|docs site|homepage|gallery|releases|"
                         r"\.pdf|官网|在线阅读|一键运行|下载|预览站|电子书)", head + "\n" + text[:3000], re.I))
    community = bool(re.search(r"(issues|discussions|discord|slack|telegram|wechat|"
                               r"群|社区|论坛)", text, re.I))
    total_words = len(re.findall(r"[A-Za-z0-9_\-]+", text)) + len(CJK.findall(text))
    is_code_project = archetype in ("library", "cli", "app", "agent")

    dims = []

    def add(name, got, cap, fix):
        dims.append({"name": name, "score": max(0, min(got, cap)), "max": cap,
                     "fix": None if got >= cap else fix})

    # A positioning (14)
    p = (4 if h1 else 0)
    p += 6 if oneliner and 20 <= len(oneliner) <= 280 else 0
    p += 2 if oneliner and re.search(r"\d", oneliner) else 0
    p += 2 if has_center or (oneliner and re.match(r"(\*\*|_)", oneliner)) else 0
    add("positioning 定位", p, 14,
        "标题后第一段写一句定位：它是什么 + 给谁 + 换来什么；20–60 字，带一个具体名词或数字。")

    # B first screen (12)
    inline_cmd = bool(re.search(r"<code>[^<]{3,120}</code>|`[a-z]+ (i|install|add|run|setup|x)[^`]{0,60}`",
                                head, re.I))
    p = (4 if badges >= 2 else 0) + (3 if images >= 1 else 0) + \
        (3 if first_fence < 40 or inline_cmd else 0) + (2 if has_center else 0)
    add("first screen 首屏", p, 12,
        "首屏补一条徽章行（≥2）、一张图/动图、40 行内出现第一个可复制代码块；居中块收拢成一体。")

    # C quickstart (18)
    p = 4 if sec["install"] else 0
    if is_code_project:
        p += 5 if install_hit else 0
        p += 3 if 0 < first_install < 120 else 0
        p += 3 if code_blocks >= 2 else 0
        p += 3 if re.search(r"```[^\n]*\n(?!\s*[#$]? ?(npm i|pip|brew|cargo|go get))", text) else 0
        if not install_hit and re.search(r"(quick ?start|get started|installation)", text, re.I) \
                and re.search(r"\[[^\]]+\]\(https?://[^)]*(learn|docs|get-started|quickstart)",
                              text, re.I):
            p += 3  # install documented on a linked page; acceptable for a mature library
        fix = ("安装段给一条可直接粘贴的命令，100 行内出现；紧跟一个能跑出结果的调用示例。"
               if p < 18 else "")
    else:
        p += 5 if hub else 0
        p += 3 if has_toc else 0
        p += 3 if entry_lines >= 10 else 0
        p += 3 if re.search(r"(who (it'?s|is) for|适合|面向|关于本书|读者|目录|contents)", text, re.I) else 0
        p += 3 if re.search(r"(动画|图解|示例|练习|可运行|runnable|interactive|playground|代码)", text, re.I) else 0
        p += 3 if entry_lines >= 100 else 0
        p += 3 if len(h2) >= 8 else 0
        fix = "首屏给入口（在线站点/下载/目录），紧跟一行「适合谁」，再给内容目录。"
    add("quickstart 上手", p, 18, fix)

    # D value (12)
    p = (4 if sec["value"] else 0) + (3 if 3 <= bullets <= 40 else 0) + \
        (2 if len(re.findall(r"\d", text[:4000])) >= 3 else 0) + \
        (3 if re.search(r"^#+\s*.*(why|what it does|是什么|为什么)", text, re.I | re.M) else 0)
    add("value 价值主张", p, 12,
        "补 3–6 条收益型要点，每条带名词或数字（延迟/体积/平台/对比数据），并留一节回答「为什么用它」。")

    # E structure (12)
    p = (4 if len(h2) >= 4 else 2 if len(h2) >= 2 else 0) + \
        (4 if has_toc or not toc_needed else 0) + (2 if not skip_level else 0) + \
        (2 if sec["usage"] else 0)
    add("structure 结构", p, 12,
        ("加目录：文档已超 220 行。" if toc_needed and not has_toc
         else "补齐二级标题（安装/用法/特性/许可证），不要跳级（## 后直接 ####）。"))

    # F trust (10)
    p = (4 if license_mention else 0) + (3 if has_ci else 0) + \
        (2 if re.search(r"(platform|支持|requires|requirement|version|node|python|"
                        r"windows|macos|linux)", text, re.I) else 0) + \
        (1 if re.search(r"(security|安全|privacy|隐私|disclaimer|免责)", text, re.I) else 0)
    add("trust 可信度", p, 10,
        "补许可证名、CI/版本徽章、支持平台与最低版本；涉及数据、网络或自动化操作时加安全/隐私一节。")

    # G craft (12)
    p = (4 if missing_alt == 0 else 2 if missing_alt <= 2 else 0) + \
        (3 if long_paras == 0 else 0) + (3 if not placeholders else 0) + \
        (2 if not broken_anchors and not broken_rel else 0)
    add("craft 工艺", p, 12,
        "图片补 alt；超过 100 词的大段拆成列表或短段；删掉 TODO/coming soon；校验锚点与相对链接。")

    # H community (6)
    p = (3 if contrib else 0) + (2 if community else 0) + (1 if 1 <= stars_cta <= 3 else 0)
    add("community 社区", p, 6,
        "补贡献入口（CONTRIBUTING / issues）与一个交流渠道；star 提示只保留一处。")

    # I freshness (4)
    p = (1 if not placeholders else 0) + (1 if total_words > 120 else 0) + \
        (1 if re.search(r"(changelog|release|更新|status|维护|maintained|version)", text, re.I) else 0) + \
        (1 if re.search(r"(deprecated|no longer maintained|已停止|已归档|archived)", text, re.I)
         or not re.search(r"\b(v?0\.\d|beta|alpha)\b", text[:400], re.I) else 0)
    add("freshness 维护信号", p, 4,
        "加一行状态（版本/最近发布/维护模式）；停更或迁移时在标题下直接指路，像 Vue 2 那样。")

    penalties = []
    if is_code_project and total_words < 150:
        penalties.append(("内容过薄（<150 词）", 8))
    if badges > 15:
        penalties.append(("徽章堆砌（>15 枚）", 3))
    if long_paras >= 3:
        penalties.append(("连续大段文字", 3))
    if is_code_project and code_blocks == 0:
        penalties.append(("代码项目无代码块", 4))
    if isinstance(mid, float) and mid > 40 and unit == "words":
        penalties.append(("句子过长（均值 >40 词）", 2))
    penalty = sum(v for _, v in penalties)

    score = max(0, sum(d["score"] for d in dims) - penalty)
    grade = "A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D"

    fixes = sorted([d for d in dims if d["score"] < d["max"]],
                   key=lambda d: d["score"] - d["max"])
    return {
        "path": path, "archetype": archetype, "score": score, "grade": grade,
        "dims": dims, "penalties": penalties,
        "stats": {"lines": len(lines), "words": total_words, "h1": h1[:1], "h2_count": len(h2),
                  "badges": badges, "images": images, "missing_alt": missing_alt,
                  "code_blocks": code_blocks, "block_langs": block_langs[:6],
                  "first_code_line": None if first_fence == 10 ** 6 else first_fence + 1,
                  "first_install_line": None if first_install == 10 ** 6 else first_install + 1,
                  "oneliner": oneliner[:280], "sentence_len": round(mid, 1), "unit": unit,
                  "cjk_ratio": cjk_ratio, "long_paragraphs": long_paras,
                  "placeholders": placeholders[:4], "toc": has_toc, "toc_needed": toc_needed,
                  "broken_anchors": broken_anchors[:5], "broken_relative_links": broken_rel[:5],
                  "bullets": bullets, "entries": entry_lines, "h2": h2_plain[:14]},
        "fixes": fixes,
    }


def render(r):
    s = r["stats"]
    out = [f"README audit — {r['path']}  [{r['archetype']}]",
           f"score {r['score']}/100  grade {r['grade']}",
           "",
           f"lines {s['lines']}  words {s['words']}  h2 {s['h2_count']}  badges {s['badges']}  "
           f"images {s['images']}  code {s['code_blocks']}  sentence {s['sentence_len']} {s['unit']}",
           f"first code block: line {s['first_code_line']}   first install cmd: line {s['first_install_line']}",
           ""]
    for d in r["dims"]:
        bar = "#" * int(round(12 * d["score"] / d["max"])) if d["max"] else ""
        out.append(f"  {d['name']:<16} {d['score']:>2}/{d['max']:<2} {bar}")
    for name, v in r["penalties"]:
        out.append(f"  penalty -{v}  {name}")
    if r["fixes"]:
        out += ["", "fix in this order (biggest loss first):"]
        for i, d in enumerate(r["fixes"], 1):
            out.append(f"  {i}. [{d['name']}] {d['fix']}")
    if s["placeholders"]:
        out.append(f"  note: leftover placeholders {s['placeholders']}")
    if s["broken_anchors"]:
        out.append(f"  note: anchor targets not found {s['broken_anchors']}")
    if s["broken_relative_links"]:
        out.append(f"  note: relative paths missing {s['broken_relative_links']}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Score a README and list prioritized fixes.")
    ap.add_argument("path")
    ap.add_argument("--repo-dir", default=None, help="check relative links against this checkout")
    ap.add_argument("--archetype", default="auto",
                    choices=["auto", "library", "cli", "app", "agent", "list", "learning"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if a.path == "-":
        tmp = "/tmp/.readme_audit_stdin.md"
        open(tmp, "w").write(sys.stdin.read())
        path = tmp
    else:
        path = a.path
    if not os.path.exists(path):
        sys.exit(f"no such file: {path}")
    r = audit(path, a.repo_dir, a.archetype)
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else render(r))


if __name__ == "__main__":
    main()
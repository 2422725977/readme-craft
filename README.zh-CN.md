<div align="center">

# readme-craft

**用 GitHub 上 187 个最高星仓库的 README 反推出来的一套写作流程，目标是让陌生人在第一屏就想安装。**

[![CI](https://img.shields.io/github/actions/workflow/status/2422725977/readme-craft/ci.yml?style=flat-square)](https://github.com/2422725977/readme-craft/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![语料](https://img.shields.io/badge/语料-187%20个%20README-informational?style=flat-square)](references/evidence.md)
[![Python](https://img.shields.io/badge/python-3.8%2B-3776AB?style=flat-square)](#环境要求)

[English](README.md) · **简体中文**

[为什么](#为什么) · [快速开始](#快速开始) · [打分](#打什么分) · [实测](#实测) · [模式](#十三条模式) · [文档](#文档)

</div>

readme-craft 是给编码 agent 用的 skill：写新仓库的 README，或改写一份没人看的 README。适合这些时刻——刚建仓库、README 太薄、说不清、或者已经过期。它把「审美」换成一张可以打分的清单，而且每一条规则都在真实榜单仓库上量过，不是编出来的。

```bash
git clone https://github.com/2422725977/readme-craft ~/.dsh/skills/readme-craft   # 约 10 秒
```

## 为什么

大部分 README 建议是个人口味，这一份是测量结果：

- 抓了**总榜、月榜、年榜共 187 个 README**，另外抓了 **30 个 80–400 星的对照组**仓库。
- 对照组的安装段和许可证覆盖率跟头部差不多，差的是**证据和结构**：徽章（中位数 0 对 3–5）、图片（0 对 1）、居中首屏（17% 对 64%）、目录（10% 对 48%）。
- 头部的第一个代码块出现在**第 101 行（中位数）**——首屏不是放代码的地方，是放定位和证据的地方。

所以这个 skill 只优化三件事，按顺序：8 秒首屏、一条真能跑的命令、一份真能证明它跑得起来的证据。

## 快速开始

### 安装

仓库根目录**就是** skill 目录（`SKILL.md` 在最外层），任何从文件夹加载 skill 的 agent 都可以直接 clone 过去：

```bash
git clone https://github.com/2422725977/readme-craft ~/.dsh/skills/readme-craft
```

DeepSeek Harness 扫描的就是上面这条路径；其他 agent 换成自己的 skills 目录即可。两个脚本是纯 Python 标准库，没有额外依赖要装。

### 跑通第一个例子

```bash
python3 ~/.dsh/skills/readme-craft/scripts/readme_audit.py README.md --repo-dir .

# 新仓库直接生成骨架（中英文标题都可）
python3 ~/.dsh/skills/readme-craft/scripts/readme_scaffold.py --archetype agent \
    --name my-skill --tagline "把工单变成测试用例" --lang zh -o README.md
```

你应该看到 100 分制的分数、九个维度的条形图、一份编号的修改清单，以及一个用 `[FILL: …]` 标出待填位置的骨架（`grep -n FILL README.md` 能一次列出所有待填项）。

## 打什么分

九个维度，另外对内容过薄、徽章堆砌、文字墙、代码项目没有代码块扣分：

| 维度 | 分值 | 拿分条件 |
| --- | --- | --- |
| 定位 | 14 | 一句话说清是什么、给谁、带一个数字 |
| 首屏 | 12 | 2 个以上徽章、一张图、40 行内出现命令 |
| 上手 | 18 | 一条安装命令、一个能跑的例子、一句「你应该看到」 |
| 价值 | 12 | 带名词和数字的要点，加一节「为什么」 |
| 结构 | 12 | 4 个以上二级标题、超过 220 行给目录、不跳级 |
| 可信 | 10 | 许可证、CI/版本、平台、安全说明 |
| 工艺 | 12 | 图片有 alt、句子短、没有 TODO、锚点能跳 |
| 社区 | 6 | 贡献入口、一个交流渠道、一处 star 提示 |
| 维护 | 4 | 状态/版本信号，停更就明说 |

等级：**A ≥ 85，B 70–84，C 55–69，D < 55**。好的 README 落在 78–90。

分数是清单不是判决，skill 里明确写了什么时候该推翻它：react/react 只有 76，是因为它有意把安装指向文档站；shadcn/ui 只有 30，是因为它故意把内容交给官网。`evals/cases.md` 把这些「该推翻 / 该停手」的场景都写成了用例。

## 实测

拿对照组里一个真实仓库（[AFAgarap/cnn-svm](https://github.com/AFAgarap/cnn-svm)）改了一遍，只使用它 README 里已有的事实：

| | 改前 | 改后 |
| --- | --- | --- |
| 分数 | 63 / C | **85 / A** |
| 行数 | 132 | 110 |
| 定位 | 缺失 | 一句话说清读者和那个负面结果 |
| 结果 | 大段散文 | 两张表 + 一行硬件 |
| 第一个代码块 | 第 21 行 | 第 26 行 |

改写后**比原文更短**。这是常态：结构和证据替代散文，字数自然下降。

## 十三条模式

从 `references/patterns.md` 压缩而来：

1. 首屏四件事：名字、定位、可信度、下一个点击。
2. 一句话语法：`<名字> 是 <品类>，给 <谁>。它 <带来什么改变>。`
3. 徽章是承诺，3–5 个，每一个都指向能打开的东西。
4. 证据压过形容词：GIF、深浅色预览、真实终端输出。
5. 快速开始只留一条路径、三步、一个预期结果。
6. 「为什么」一节，最好是对比表，横轴是读者真正在意的指标。
7. FAQ 用 `<details>` 折叠，问题原样抄自 issue。
8. 预览版、停更、搬迁，一律在首屏挂状态条。
9. 语言切换放在前五行。
10. 长度跟仓库类型走：清单可以长，库不该长。
11. 社区与社交证明放最后，只出现一次。
12. 能枚举的东西一律用表格。
13. 极简只有在「完整」时才成立。

## 仓库类型

写之前先选形状：`library`、`cli`、`app`、`agent`、`list`、`learning`。每种在首屏欠读者的东西不一样——清单欠一个收录标准，书欠一个读者画像，agent 欠一句示例调用。

## 仓库结构

```
SKILL.md                 agent 读的 skill 本体：流程、评分标准、规则
references/evidence.md   测量：队列、章节覆盖率、边界与局限
references/patterns.md   13 条模式，每条配范例
references/templates.md  可粘贴块：首屏、徽章、状态条、FAQ、许可证
scripts/readme_audit.py        给 README 打分（9 维度、6 种类型、--json）
scripts/readme_scaffold.py     生成带 [FILL] 的骨架，中英双语
data/corpus.json         187 个仓库：星数、体量、标题、徽章、分数
evals/cases.md           六个判断用例，用来回归测试 skill 本身
```

## 常见问题

<details>
<summary>中文 README 也能测吗？</summary>

能。语料里 24/187 是中文主导仓库；脚本会先判断 CJK 比例再选句长度量，所以中文不会被误判成「句子太长」。`--lang zh` 会把骨架里每个标题本地化。本仓库的 `README.zh-CN.md` 就是被自己打分过的。

</details>

<details>
<summary>会不会把我的 README 越改越长？</summary>

通常更短。上面那次改写从 132 行降到 110 行，同时涨了 22 分——因为表格和要点替代了段落。skill 的顺序是先删后加，就是为了这个。

</details>

<details>
<summary>我的 README 是有意指向文档站的，分数低要紧吗？</summary>

不要紧。shadcn/ui 就是这么做的，九万星、30 分。`evals/cases.md` 把这个场景写成「该推翻分数」而不是「该改 README」。

</details>

## 环境要求

- Python 3.8+（纯标准库，脚本不需要安装依赖）
- 任何有 README 的仓库，或者还没有 README 的仓库

## 文档

- [语料与测量](references/evidence.md) —— 队列大小、章节覆盖率、评分验证、数据边界。
- [模式](references/patterns.md) —— 13 条模式，每条给出范例和它替代的反模式。
- [模板](references/templates.md) —— 可直接粘贴的块：首屏、徽章、状态条、语言切换、安装、终端实录、FAQ、对比表、star 曲线、许可证。
- [评测用例](evals/cases.md) —— 六个用例和预期诊断，用来确认 skill 仍然按预期工作。
- [语料数据](data/corpus.json) —— 上面每个数字背后的 187 行记录，含各自拿到的分数，可自行核对。

## 参与贡献

欢迎 issue 和 PR。提 PR 前：`python3 scripts/readme_audit.py README.md --repo-dir .` 的分数不能倒退；新增规则必须在 `references/evidence.md` 里有对应的语料数字。

如果它帮你省了一次改写，一颗 star 能让下一个人找到它。

## 许可证

MIT —— 见 [LICENSE](LICENSE)。
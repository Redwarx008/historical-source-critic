# historical-source-critic · 史料求真审查

一个给 AI 代理用的 skill：用一套可定量的通用准则评估史料置信度，检查历史评价中的双重标准，检验历史概念、套话和流行断言。

思路来自杜车别的知乎想法：<https://www.zhihu.com/pin/2101343927269904867>

## 三个模块

| 模块 | 解决的问题 |
|---|---|
| A. 史料置信度评分 | 这条记载有多可信？7 个维度各 0–5 分，加权成 0–100 分，致命缺陷封顶 |
| B. 一致性检验 | 评价标准是否前后一致、有无双重标准？ |
| C. 说法检验 | 某个概念、套话或流行断言站不站得住？ |

评分维度：作者与对象的关系、作者与事件的关系、成书距事件、面世距成书、载体首次出现距自称面世、版本流传、独立佐证。细则见 [references/credibility-rubric.md](references/credibility-rubric.md)。

## 安装

**Claude Code**

```bash
git clone https://github.com/Redwarx008/historical-source-critic.git ~/.claude/skills/historical-source-critic
```

**Codex CLI**

```bash
git clone https://github.com/Redwarx008/historical-source-critic.git ~/.codex/skills/historical-source-critic
```

**Claude 应用（claude.ai / 桌面版）**：把本仓库打包成 zip，在设置的 Skills 里上传。

装好后不需要特别调用，查找、整理、引用史料时代理会自动使用。普通查资料只守基本纪律（不编造出处、标明转引、指出矛盾、说明史料性质），遇到关键或有争议的说法才进入完整评分。

想让代理每次查史料都稳定启用，可以在全局指令（Claude Code 的 `~/.claude/CLAUDE.md`、Codex 的 `~/.codex/AGENTS.md`）里加一句："查找、整理或引用历史史料时，使用 historical-source-critic skill。"

## 评分脚本

```bash
python scripts/score.py ratings.json
```

输入格式见脚本开头注释。Windows 下如遇编码问题，先设置环境变量 `PYTHONUTF8=1`。

## 许可证

[MIT](LICENSE)

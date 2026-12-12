# sakurai-skill（中文版）

从 YouTube「[樱井政博的游戏制作](https://www.youtube.com/@sora_sakurai_jp)」**全 257 期正片字幕**整理而成的、汇总游戏制作原则的 Agent Skill（可在 Claude Code 等中使用的 `SKILL.md`）。

在思考、评审、修改游戏的企划、游戏性、难度、奖励、开场、操作手感（命中停顿、跳跃、相机）、动作、特效、美术、UI、声音、参数调整、调试、团队运营、企划书、宣传时使用；在被说“不好玩”“没有手感”“拖沓”“平淡”“太难/太简单”“没人玩”需要修改时也使用。

> 非官方同人作品。与樱井政博及有限公司 Sora 无关。内容是 AI 对视频内容的摘要，并非樱井本人的发言。准确内容请到原视频确认。
> 本仓库是 [kociden/sakurai-skill](https://github.com/kociden/sakurai-skill) 的中文翻译版（原文为日文）。

## 先从视频看起

**[X 的介绍帖](https://x.com/MvKWt5XpPV36233/status/2120977715864252887)** 附有使用方法的视频（约 100 秒）。能看到这个技能能做什么（怎么装、怎么提要求、怎么给手感加料、由别的 AI 评审、重新审视关卡设计等），还结合作例游戏一起演示，先看一遍会更容易理解。

## 安装方法

```bash
git clone https://github.com/viperasi/sakurai-skill-cn.git
cp -r sakurai-skill-cn/skills/sakurai ~/.claude/skills/
```

在 Claude Code 里说“如果是樱井会怎么做？”“评审一下这个游戏的手感”等，它就会被加载。

## 作例：弹反（ハジキ）

<img src="examples/hajiki/hajiki_icon.gif" width="160" align="right">

这是加载本技能的 AI 代理从企划到打磨、标题、图标一手做出来的 Godot 4.6 单画面动作游戏。把敌人的子弹引得越久，反击就越强。

- [在 unityroom 上玩](https://unityroom.com/games/hajiki)
- [这个游戏参考了技能的哪些地方（带视频编号）](examples/hajiki/README.md)

<br clear="right">

## 内容

```
skills/sakurai/
  SKILL.md            原则摘要（14 章）与评审·企划·修正手感的步骤
  references/         按类别排列每期视频的要点（只在需要时读）
    gameplay.md  planning.md  concepts.md  specs.md  motion.md  effects.md  graphics.md
    ui.md  sound.md  tech.md  team.md  mindset.md  pr.md  misc.md
tools/
  to_text.py          把字幕（srv1）变成不带时间的正文
  build_refs.py       把要点笔记按类别重排到 references/
```

- `SKILL.md` 约 9 千字。为了减轻加载，把具体数值、步骤、作品案例分到 `references/`，只读需要的类别。
- 每个要点都带视频通号（从旧到新的 001〜259）和标题，可以回溯到原视频。

## 与既有 Sakurai-Skills 的区别

同样基于这个频道的技能还有 [kokuren333/Sakurai-Skills](https://github.com/kokuren333/Sakurai-Skills)（比本仓库更早公开）。目的相近，但做法和取向不同。

| | kokuren333/Sakurai-Skills | 本仓库 |
|---|---|---|
| 依据的素材 | 由 Gemini 摘要的合集视频（不含闲聊）的中间笔记。README 说没有与视频核对 | 直接取得全 257 期正片的自动字幕再摘要 |
| 范围 | 原则 177 条＋横向原则 17 条 | 全部 257 期（闲聊回也收录在 `misc.md`） |
| 语言 | 以英语为主（有日语 README） | 日语 → 中文（本仓库） |
| 形态 | 24 个按任务划分的技能、路由器、检查清单、原则图谱、lint 规则、测试，体系完整 | 一个技能（SKILL.md＋14 个参考文件）的轻量做法 |
| 出处的追溯 | 用 SOURCE / GENERALIZED / AGENT 三层，把原始笔记的记述与解释分开记录 | 每个要点带视频编号与标题 |
| 适合的用法 | 在大项目里，按工序体系化地轮转评审和检查 | 在日常对话里随手加载，连具体数值、步骤、作品案例一起引 |

两者都是 AI 摘要，并没有经过人工全部核对。本仓库的源头是自动字幕，所以听错的地方可能留在摘要里。

## 注意

- 原则基于樱井氏偏大作、偏动作的经验，与类型或规模不合的地方不要生搬硬套，要以目的（让玩的人开心）为前提重新解读。
- 发现错误或遗漏，请在 issue 里告诉我。

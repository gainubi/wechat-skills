# WeChat Writing Skills

这是一套帮你写公众号的 Skill，可以直接装到 OpenClaw 里用。当然，这套 Skill 不是让 AI 替我们写一些很水的文章，我开源的核心目的是希望让 AI 可以降低我们的写作门槛，同时，也把写作过程中的资产，能够固化为一个的Skill。 

## 作者

[小盖](https://xhslink.com/m/3CC1wzGEmwa)

## 包含哪些技能

1. **wechat-topic-outline-planner**
从粗略的想法、参考资料、语音底稿等背景信息中，找出来可以写的选题，并推进到大纲阶段。


2. **wechat-draft-writer**
大纲确认后，按你的文风 DNA 写一份满足要求的初稿。

3. **wechat-title-generator**
根据正文内容生成 8 个标题，打分排序，推荐最优解。

4. **wechat-style-profiler**
从你的 3-10 篇历史文章里，提炼出你的文风 DNA。提炼一次，长期迭代和复用。

5. **thesis-word-formatter**
面向大学生毕业论文的 Word 排版 Skill。优先读取学校模板、学院规范或往届样例，再对论文做目录、页码、标题层级、图表题注、参考文献、附录等格式检查和整理；如果用户明确没有模板，再退回通用规则。

## Skill 目录结构

```text
wechat-skills/
├── README.md
├── wechat-topic-outline-planner/
│   ├── SKILL.md
│   ├── agents/
│   └── references/
├── wechat-draft-writer/
│   ├── SKILL.md
│   ├── agents/
│   └── references/
├── wechat-title-generator/
│   ├── SKILL.md
│   ├── agents/
│   └── references/
├── wechat-style-profiler/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   └── scripts/
└── thesis-word-formatter/
    ├── SKILL.md
    ├── agents/
    └── references/
```

## 怎么用

分两步：第一次使用前，先做一次初始化，生成自己的文风 DNA md。然后就是日常写作。

**初始化（只做一次）**

1. 上传 3-10 篇你写过的文章。
2. 跑一遍 `wechat-style-profiler`，生成你的文风画像。觉得哪里不对可以手动校准。
3. 注意，AI 生成的画像永远都只是初稿，需要我们不断的迭代。

**日常写作（每篇文章）**

1. 跑 `wechat-topic-outline-planner`，确定选题和大纲。
2. 跑 `wechat-draft-writer`，按你的文风 DNA 写初稿。
3. 跑 `wechat-title-generator`，生成标题，你从中选一个

## 设计原则

1. 每一步只做一件事，不混在一起。
2. 强调证据和边界，少说空话。
3. 默认适配微信阅读体验：段落短、结构清晰。
4. 允许个性表达，但保证流程可复用。


## 安装

直接把文件发送给 OpenClaw 就好。剩下的他知道怎么干。

## 建议

希望这个Skill 能起到抛砖引玉的作用。因为我一直觉得，最好的 Skill 就是让 AI 可以根据自己的经验和工作流抽象为自己的Skill，这样才有实际价值。毕竟，天底下关于怎么写文章，一千个哈姆雷特有一千种说法。

你完全可以在我的 Skill 基础上，继续优化，迭代，加入自己的规范。

另外，再配合[公众号发布的 Skill](https://github.com/jihe520/social-push/tree/main)，我们已经完全可以做到让 OpenClaw 全自动的排版公众号。

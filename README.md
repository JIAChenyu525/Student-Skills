# Student Skills

专为中国大学生设计的 AI Skills 生态。每一个 skill 都从真实痛点出发，解决真实问题。

## 这是什么

Student Skills 是一组可复用的 AI 能力模块（Skills），让你的 AI 助手变成真正懂大学生的学习伙伴。

不是"万能问答机器人"，而是**封装了完整工作流的专业助手**——从需求分析到最终输出，每一步都引导你做得更好。

## 快速开始

### 方式一：手动安装

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/student-skills.git

# 复制你需要的 skill 到 Claude Code 的 skills 目录
cp -r student-skills/skills/paper-writer ~/.claude/skills/
```

### 方式二：单独安装

直接下载某个 skill 目录，放到 `~/.claude/skills/` 下即可。

## Skill 列表

| Skill | 描述 | 状态 |
|-------|------|------|
| [paper-writer](skills/paper-writer/) | 论文写作助手：大纲生成、逐段写作、格式检查、降重建议 | ✅ 可用 |
| [lab-report](skills/lab-report/) | 实验报告助手：数据处理、误差分析、报告撰写、格式检查 | ✅ 可用 |
| [resume-optimizer](skills/resume-optimizer/) | 简历优化：JD 分析、STAR 法则包装、匹配度优化 | ✅ 可用 |

## 使用示例

### 论文写作助手

```
帮我写一篇关于深度学习在医疗影像中应用的本科毕设论文，要求2万字
```

AI 会引导你完成 5 步流程：收集需求 → 生成大纲 → 逐段写作 → 格式检查 → 降重建议

### 实验报告助手

```
帮我写一份大学物理实验报告，实验内容是用拉伸法测钢丝的杨氏模量
```

AI 会引导你：确认实验信息 → 整理数据 → 计算误差 → 撰写分析 → 检查格式

### 简历优化助手

```
我想投字节跳动的后端开发实习，这是JD：[粘贴JD内容]，帮我优化简历
```

AI 会引导你：分析 JD → 梳理经历 → STAR 包装 → 匹配度优化 → 格式检查

## 目录结构

```
student-skills/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── skills/
│   ├── paper-writer/          # 论文写作助手
│   │   ├── SKILL.md
│   │   └── references/        # GB/T 7714、论文结构、降重策略、格式检查
│   ├── lab-report/            # 实验报告助手
│   │   ├── SKILL.md
│   │   └── references/        # 数据处理、报告模板、常见实验范例
│   └── resume-optimizer/      # 简历优化助手
│       ├── SKILL.md
│       └── references/        # STAR法则、JD分析、简历格式规范
└── templates/
    └── skill-template/        # 新 skill 模板
```

## 贡献

欢迎贡献新的 skill！请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

特别欢迎：
- 来自不同专业的 skill（医学、法学、艺术等）
- 针对特定场景的 skill（考研、考公、留学申请等）
- 对现有 skill 的改进建议

## 设计原则

1. **痛点驱动** — 每个 skill 必须解决一个真实、高频的痛点
2. **工作流而非问答** — 封装完整的工作流程，不是简单的 Q&A
3. **引导而非替代** — 帮你做得更好，不是帮你做
4. **中文优先** — 面向国内大学生，中文触发、中文输出
5. **平台无关** — 核心是 SKILL.md，可适配各种 AI 平台

## License

MIT

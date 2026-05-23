# 贡献指南

感谢你对 Student Skills 的兴趣！我们欢迎任何形式的贡献。

## 如何贡献

### 提交新 Skill

1. Fork 本仓库
2. 复制 `templates/skill-template/` 到 `skills/your-skill-name/`
3. 按照模板中的注释填写内容
4. 在本地测试你的 skill（安装到 `~/.claude/skills/` 后实际使用几轮）
5. 提交 PR

### 改进现有 Skill

1. Fork 本仓库
2. 修改对应的 skill 文件
3. 提交 PR，说明你改了什么、为什么改

### 报告问题

在 Issues 中描述你遇到的问题，包括：
- 你使用的是哪个 skill
- 你说了什么（触发 prompt）
- 期望的行为 vs 实际的行为

## Skill 质量标准

一个好的 skill 应该满足：

### 必须满足

- [ ] 有真实、高频的使用场景（不是想象出来的需求）
- [ ] SKILL.md 的 description 能准确触发（测试过至少 3 种不同的说法）
- [ ] 工作流步骤清晰，用户知道每一步该做什么
- [ ] 不包含有害内容或鼓励学术不端
- [ ] reference 文件内容准确、有实际参考价值

### 建议满足

- [ ] 提供 2-3 个使用示例（在 PR 描述中）
- [ ] reference 文件包含真实案例而非占位符
- [ ] 考虑了边界情况（如用户输入不完整时的处理）

## 提交规范

### Commit Message

```
类型(skill名): 简短描述

类型包括：
- feat: 新功能/新 skill
- fix: 修复 bug
- docs: 文档更新
- refactor: 重构（不改变功能）
- style: 格式调整
```

示例：
```
feat(paper-writer): 添加开题报告模板
fix(paper-writer): 修复参考文献格式中页码分隔符错误
docs: 更新 README 添加安装说明
```

### PR 描述模板

```markdown
## 改动内容

[简述你做了什么]

## 为什么

[这个改动解决了什么问题]

## 测试

[你是怎么测试的，触发了几次，效果如何]
```

## Skill 编写最佳 Practices

### Description 写法

```yaml
# 好的 description — 描述场景和症状
description: >-
  Use when the user needs to write a lab report for science or engineering courses.
  Activate on: 实验报告, 实验数据, 课设报告, 实验分析, 数据处理.
  Do NOT activate for: research papers, theses.

# 不好的 description — 描述功能而非场景
description: >-
  This skill helps users write lab reports with structured templates.
```

### Reference 文件

- 用具体示例，不用占位符
- 用表格和列表，减少大段文字
- 保持更新——过时的信息比没有信息更糟

### 工作流设计

- 每步只做一件事
- 步骤之间有明确的衔接
- 考虑用户可能跳步或提供不完整信息的情况

## 社区

- 有问题先看 Issues 是否已有人提出
- 欢迎在 Discussions 中讨论新 skill 的想法
- 尊重每一个人，我们都是从学生过来的

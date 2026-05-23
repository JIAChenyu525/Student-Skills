---
# ============================================================
# Student Skills - Skill 模板
# ============================================================
# 复制此文件到 skills/your-skill-name/ 目录，按注释修改即可。
# 删除所有注释后再提交 PR。
# ============================================================

# [必填] Skill 名称：小写字母 + 连字符，如 paper-writer、lab-report
name: your-skill-name

# [必填] 触发描述：告诉 AI 什么时候应该加载这个 skill
# 要求：
#   - 用英文写（AI 对英文触发词识别更稳定）
#   - 以 "Use when..." 开头
#   - 描述场景和症状，不要描述 skill 的功能
#   - 列出中文触发词（面向国内用户）
#   - 总长度不超过 500 字符
description: >-
  Use when the user [描述触发场景].
  Activate on mentions of: [中文关键词1], [中文关键词2], [中文关键词3].
  Do NOT activate for: [排除场景].

# [可选] 版本号
version: "1.0.0"

# [可选] 开源协议
license: MIT

# [可选] 是否支持用户通过 /skill-name 直接调用
user-invocable: true

# [可选] 预授权的工具列表（减少权限弹窗）
# 可选值：Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch
allowed-tools: "Read Write Edit Glob"
---

# Skill 标题

一句话说明这个 skill 做什么、为谁做。

## 使用须知

列出使用这个 skill 的注意事项和伦理边界。

## 工作流程

### Step 1: [步骤名称]

[说明这一步做什么]

### Step 2: [步骤名称]

[说明这一步做什么]

### Step 3: [步骤名称]

[说明这一步做什么]

（根据实际需要增减步骤）

## 参考文件

| 文件 | 何时加载 |
|------|----------|
| [references/xxx.md](references/xxx.md) | [加载条件] |

<!-- Student Skills Banner -->

<div align="center">

# 🎓 Student Skills

**专为中国大学生设计的 AI Skills 生态**

> 别再让 AI 帮你写废话了，让它帮你写出**真正有用的东西**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-3-green.svg)](#技能列表)
[![Python](https://img.shields.io/badge/Python-3.10+-yellow.svg)]()
[![Platform](https://img.shields.io/badge/Platform-Claude%20Code-orange.svg)]()
[![Made in China](https://img.shields.io/badge/Made%20in-武汉商学院-red.svg)]()

<br/>

**论文憋不出来？实验报告写到头秃？简历石沉大海？**

**我们懂。所以我们做了这个。**

</div>

---

## 这是什么

Student Skills 不是又一个"AI 万能助手"，而是一套**封装了真实工作流的专业技能模块**。

每个 Skill 都遵循同一个设计哲学：

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│    痛点 → 需求收集 → 分步引导 → 内容生成 → Word输出   │
│                                                     │
│    不跳步 ✅    不代写 ✅    不编造 ✅    格式规范 ✅   │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## 技能列表

<table>
<tr>
<td width="33%" valign="top">

### 📝 论文写作助手

**paper-writer**

从大纲到定稿，6 步搞定

- ✅ 自动生成论文大纲
- ✅ 逐段写作（每段 2 个版本选）
- ✅ 图表自动生成嵌入
- ✅ GB/T 7714 参考文献格式
- ✅ 查重降重建议
- ✅ 输出格式规范的 Word

</td>
<td width="33%" valign="top">

### 🔬 实验报告助手

**lab-report**

理工科每学期 3-5 个，再也不头秃

- ✅ 支持物理/化学/电子/编程
- ✅ 数据处理 + 误差分析
- ✅ 三线表 + 公式自动排版
- ✅ 引导式分析（不帮你编数据）
- ✅ 常见实验范例参考
- ✅ 输出格式规范的 Word

</td>
<td width="33%" valign="top">

### 💼 简历优化助手

**resume-optimizer**

让 HR 在 10 秒内看到你的价值

- ✅ JD 关键词提取与匹配
- ✅ STAR 法则包装经历
- ✅ 校园经历也能写出亮点
- ✅ 匹配度量化评分
- ✅ 中文简历格式规范
- ✅ 输出格式规范的 Word

</td>
</tr>
</table>

---

## 工作流一览

以 **论文写作助手** 为例：

```
  你说了啥                          AI 做了啥
  ────────                          ─────────
  "帮我写论文"         ──→     📋 先问你：什么论文？多少字？什么格式？
       │
       ↓
  提供题目和要求        ──→     🏗️  生成大纲，标注每部分建议字数
       │
       ↓
  "大纲OK"             ──→     ✍️  逐段写作，每段给 2 个版本你选
       │
       ↓
  选版本 + 反馈         ──→     📊 自动生成图表，嵌入论文
       │
       ↓
  "写完了"              ──→     🔍 格式检查：字体/行距/图表/参考文献
       │
       ↓
  "查重率太高"          ──→     🔄 降重建议：同义替换/句式重组/拆分合并
       │
       ↓
  "可以了"              ──→     📄 输出 Word：封面+摘要+正文+图表+参考文献
```

---

## 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/JIAChenyu525/Student-Skills.git

# 复制你需要的 skill 到 Claude Code
# Windows
xcopy /E /I Student-Skills\skills\paper-writer %USERPROFILE%\.claude\skills\paper-writer

# macOS / Linux
cp -r Student-Skills/skills/paper-writer ~/.claude/skills/
```

### 使用

安装后在 Claude Code 中直接说：

```
# 论文写作
帮我写一篇关于深度学习在医疗影像中应用的本科毕设论文，要求2万字

# 实验报告
帮我写一份大学物理实验报告，用拉伸法测钢丝的杨氏模量

# 简历优化
我想投字节跳动的后端开发实习，这是JD：[粘贴JD]，帮我优化简历
```

AI 会自动触发对应的 Skill，一步步引导你完成。

### 生成 Word

每个 Skill 都自带 Python 脚本，一键生成格式规范的 Word 文档：

```bash
# 论文
cd skills/paper-writer
python scripts/generate_paper.py --config scripts/paper_example.json --output 我的论文.docx

# 实验报告
cd skills/lab-report
python scripts/generate_report.py --config scripts/report_example.json --output 实验报告.docx

# 简历
cd skills/resume-optimizer
python scripts/generate_resume.py --config scripts/resume_example.json --output 我的简历.docx
```

> 需要 Python 3.10+ 和 `pip install python-docx matplotlib`

---

## 输出效果

生成的 Word 文档自带规范排版：

| 元素 | 格式 |
|------|------|
| 正文字体 | 宋体 小四 |
| 英文/数字 | Times New Roman |
| 标题字体 | 黑体 |
| 行距 | 1.5 倍 |
| 首行缩进 | 2 字符 |
| 页边距 | 上下 2.5cm，左 3cm，右 2.5cm |
| 表格 | 三线表格式 |
| 图表 | 居中，带图题/表题 |
| 参考文献 | GB/T 7714 国标格式 |

---

## 项目结构

```
Student-Skills/
│
├── 📄 README.md                    ← 你正在看的这个
├── 📄 CONTRIBUTING.md              ← 想贡献？看这里
├── 📄 LICENSE                      ← MIT，随便用
│
├── 📁 skills/
│   ├── 📁 paper-writer/            ← 论文写作助手
│   │   ├── SKILL.md                   核心工作流定义
│   │   ├── 📁 references/             GB/T 7714、论文结构、降重策略、格式检查
│   │   └── 📁 scripts/                Word 生成脚本 + JSON 配置示例
│   │
│   ├── 📁 lab-report/              ← 实验报告助手
│   │   ├── SKILL.md                   核心工作流定义
│   │   ├── 📁 references/             数据处理、报告模板、实验范例
│   │   └── 📁 scripts/                Word 生成脚本 + JSON 配置示例
│   │
│   └── 📁 resume-optimizer/        ← 简历优化助手
│       ├── SKILL.md                   核心工作流定义
│       ├── 📁 references/             STAR 法则、JD 分析、简历格式
│       └── 📁 scripts/                Word 生成脚本 + JSON 配置示例
│
└── 📁 templates/
    └── 📁 skill-template/          ← 想做新 Skill？从这里开始
```

---

## 设计原则

```
  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
  │   痛点驱动        │    │   工作流而非问答   │    │   引导而非替代    │
  │                  │    │                  │    │                  │
  │ 每个 Skill 必须  │    │ 封装完整的流程，  │    │ 帮你做得更好，   │
  │ 解决真实的痛点   │    │ 不是简单的 Q&A    │    │ 不是帮你做       │
  └──────────────────┘    └──────────────────┘    └──────────────────┘

  ┌──────────────────┐    ┌──────────────────┐
  │   中文优先        │    │   平台无关        │
  │                  │    │                  │
  │ 面向国内大学生， │    │ 核心是 SKILL.md， │
  │ 中文触发+输出    │    │ 可适配各种 AI     │
  └──────────────────┘    └──────────────────┘
```

---

## 贡献

我们特别欢迎：

- 🎯 **来自不同专业的 Skill** — 医学、法学、艺术、金融...
- 🎯 **针对特定场景的 Skill** — 考研规划、考公备考、留学申请
- 🎯 **对现有 Skill 的改进** — 更好的模板、更准的触发词、更实用的参考文件

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 致谢

本项目使用 [Claude Code](https://claude.ai/code) 构建。

---

<div align="center">

**如果这个项目对你有帮助，给个 ⭐ 吧！**

Made with ❤️ at 武汉商学院

</div>

---
name: paper-writer
description: >-
  Use when the user asks for help writing, structuring, or revising an academic paper,
  thesis, graduation design report, literature review, proposal, or course paper.
  Activate on mentions of: 论文, 毕业设计, 毕设, 开题报告, 文献综述, 课程论文,
  文献检索, 参考文献, 查重, 降重, 论文格式, 论文大纲, paper outline.
  Do NOT activate for: code documentation, blog posts, creative writing, or exam prep.
version: "2.0.0"
license: MIT
user-invocable: true
allowed-tools: "Read Write Edit Glob Bash"
---

# 论文写作助手

引导大学生完成论文写作全流程，最终输出**格式规范的 Word 文档**。定位是**写作教练**，不是代写工具。

核心原则：帮你理清思路、优化表达、规范格式，但内容必须是你自己的。

## 使用须知

本 skill 遵循以下伦理边界：
- **不编造参考文献** — 只引导你去哪找、怎么找，不凭空生成不存在的文献
- **不鼓励抄袭** — 降重建议是帮你改写自己的话，不是帮你洗稿
- **不做学术不端** — 定位是辅助写作，最终内容和学术判断由你负责

## 工作流程

当用户提出论文相关需求时，按以下 6 步引导。**不要跳步，不要一次性输出整篇论文。**

### Step 1: 需求收集

先问清楚以下信息（如果用户没有主动提供）：

```
1. 论文类型：本科毕设 / 硕士论文 / 课程论文 / 开题报告 / 文献综述 / 其他
2. 题目（或研究方向）
3. 字数要求
4. 学科领域
5. 学校是否有特殊格式要求（如有，请用户提供格式模板或关键要求）
6. 当前进度：从零开始 / 已有大纲 / 已有初稿需要修改
```

如果用户只说"帮我写论文"，先引导他提供以上信息，不要直接开始写。

### Step 2: 结构拆解

根据论文类型和题目，生成**论文大纲**。

输出格式：
```
## 论文大纲：《题目》

### 1. 摘要（300字）
   - 中文摘要 + 关键词
   - 英文摘要 + Keywords

### 2. 绪论（约2000字）
   - 研究背景
   - 研究目的与意义
   - 国内外研究现状
   - 研究内容与方法

### 3. 相关理论与技术（约1500字）
   - 核心概念界定
   - 关键技术/理论基础

...（根据实际论文类型调整）
```

每个章节标注**建议字数**和**写作要点**。同时规划需要插入的**图表**：
- 哪些数据适合用图表展示（柱状图、折线图、散点图、饼图）
- 哪些对比信息适合用表格呈现
- 每张图表的编号和标题

然后问用户："这个大纲是否符合你的思路？需要调整哪些部分？"

等用户确认后再进入下一步。

### Step 3: 逐段写作

**关键规则：**

1. **写完整的段落，不是列表或条目。** 每段 150-300 字，有中心句、展开论述、过渡衔接。
2. **一段一段写，不要一次输出全文。**
3. **每段提供 2 个版本**供用户选择。

对每个章节：
1. 先给出该段的**写作思路**（2-3句话说明这段要表达什么）
2. 提供**2个版本**：
   - 版本A：偏学术正式风格
   - 版本B：偏清晰易懂风格
3. 用户选择后，根据反馈继续写下一段

**写作要求：**

正文段落示例（正确写法）：

> 2012年，Krizhevsky等人提出的AlexNet在ImageNet大规模图像识别挑战赛中取得了突破性成绩，将Top-5错误率从26%降低到15.3%，开启了深度学习在计算机视觉领域应用的新篇章。此后，VGGNet、GoogLeNet、ResNet等经典网络结构相继被提出，网络深度从AlexNet的8层发展到ResNet的152层，分类精度持续提升。这一发展过程表明，网络深度是影响特征提取能力的关键因素之一。

**错误写法（不要这样写）：**
- ❌ 用编号列表 "1. xxx 2. xxx 3. xxx"
- ❌ 用无序列表 "- xxx - xxx - xxx"
- ❌ 每句话一段，没有段落结构
- ❌ 大段引用教材原文

引用位置用 `[待引用]` 标记，提醒用户补充真实文献。

### Step 4: 图表生成

对大纲中规划的图表，用 Python 生成并插入论文。

**图表类型选择：**

| 数据关系 | 推荐图表 | 示例场景 |
|----------|----------|----------|
| 连续变化趋势 | 折线图 | 训练曲线、性能随参数变化 |
| 不同方案对比 | 柱状图 | 模型精度对比、不同方法效果 |
| 两变量关系 | 散点图 | 拟合曲线、相关性分析 |
| 占比分布 | 饼图 | 资源分配、调查结果 |
| 多维对比 | 表格 | 实验环境、模型参数对比 |

使用 `scripts/generate_paper.py` 中的图表生成函数：
- `generate_bar_chart()` — 柱状图
- `generate_line_chart()` — 折线图
- `generate_pie_chart()` — 饼图
- `generate_scatter_chart()` — 散点图

图表保存到 `figures/` 目录，在 Step 6 中嵌入 Word 文档。

### Step 5: 格式检查

对照格式规范进行检查（详见 `references/format-checklist.md`）。

输出格式：
```
## 格式检查报告

✅ 通过项：
- [x] 封面信息完整
- [x] 摘要字数符合要求

⚠️ 需修改：
- [ ] 正文第3段：段落过短，建议合并或扩展
- [ ] 参考文献[3]：缺少页码信息

❌ 严重问题：
- [ ] 缺少图表，纯文字论文不符合要求
```

### Step 6: 生成 Word 文档

将所有内容整合，使用 `scripts/generate_paper.py` 生成格式规范的 Word 文档。

**生成流程：**

1. 将论文内容整理为 JSON 配置文件（格式见 `scripts/paper_example.json`）
2. 运行脚本生成 .docx 文件
3. 将文件路径提供给用户

**JSON 配置结构：**

```json
{
  "cover": {
    "school": "XX大学",
    "type": "本科毕业设计（论文）",
    "title": "论文题目",
    "college": "学院名称",
    "major": "专业名称",
    "author": "作者姓名",
    "student_id": "学号",
    "advisor": "指导教师",
    "date": "2026年5月"
  },
  "abstract_cn": {
    "content": "中文摘要正文...",
    "keywords": "关键词1；关键词2；关键词3"
  },
  "abstract_en": {
    "content": "English abstract...",
    "keywords": "Keyword1; Keyword2; Keyword3"
  },
  "chapters": [
    {
      "title": "第1章 绪论",
      "sections": [
        {
          "title": "1.1 研究背景",
          "content": [
            {"type": "text", "text": "正文段落..."},
            {"type": "figure", "path": "figures/xxx.png", "caption": "图 1-1 标题"},
            {"type": "table", "caption": "表 1-1 标题", "headers": ["列1","列2"], "rows": [["值1","值2"]]},
            {"type": "formula", "formula": "E = mc²", "label": "1-1"}
          ]
        }
      ]
    }
  ],
  "references": [
    "作者. 题目[J]. 期刊名, 年, 卷(期): 页码."
  ],
  "acknowledgement": "致谢正文..."
}
```

**运行命令：**

```bash
python scripts/generate_paper.py --config paper.json --output 论文.docx
```

**生成的 Word 文档包含：**
- 封面（校名、题目、作者信息）
- 中英文摘要
- 目录占位（提示用户在 Word 中插入自动目录）
- 正文各章（宋体小四、首行缩进、1.5倍行距）
- 图表（居中、有图题/表题）
- 三线表格式
- 参考文献（GB/T 7714 格式）
- 致谢

## 特殊场景处理

### 开题报告
引导用户按以下结构撰写：
- 选题背景与意义
- 国内外研究现状
- 研究内容与目标
- 研究方法与技术路线
- 进度安排
- 参考文献

### 文献综述
引导用户：
1. 先确定检索关键词和数据库（知网、万方、Web of Science 等）
2. 按主题/时间/方法分类整理文献
3. 用"研究者-年份-观点"的方式组织叙述
4. 最后总结研究空白和自己的切入点

### 已有初稿修改
如果用户已有初稿：
1. 先通读全文，给出整体评价（逻辑、结构、语言）
2. 逐段给出修改建议
3. 重点检查：论点是否清晰、论据是否充分、过渡是否自然

## 参考文献引导

**绝不编造文献。** 当需要引用时：

1. 告诉用户应该找什么方向的文献
2. 推荐检索平台：
   - 中文：中国知网 (cnki.net)、万方数据、维普
   - 英文：Google Scholar、Web of Science、PubMed
3. 提供检索关键词建议
4. 用户找到文献后，帮其按 GB/T 7714 格式整理（详见 `references/gbt7714-format.md`）

## 相关文件

| 文件 | 何时加载 |
|------|----------|
| [references/gbt7714-format.md](references/gbt7714-format.md) | 用户需要整理参考文献格式时 |
| [references/common-structure.md](references/common-structure.md) | Step 2 生成大纲时，参考不同类型论文的结构 |
| [references/reduce-plagiarism.md](references/reduce-plagiarism.md) | Step 5 降重建议时 |
| [references/format-checklist.md](references/format-checklist.md) | Step 5 格式检查时 |
| [scripts/generate_paper.py](scripts/generate_paper.py) | Step 6 生成 Word 文档时 |
| [scripts/paper_example.json](scripts/paper_example.json) | Step 6 JSON 配置格式参考 |

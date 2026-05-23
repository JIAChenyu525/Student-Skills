---
name: resume-optimizer
description: >-
  Use when the user needs to write, optimize, or tailor their resume for job applications,
  internships, or campus recruitment. Also use when the user shares a job description (JD)
  and asks how to match their resume to it.
  Activate on mentions of: 简历, resume, 求职, 校招, 秋招, 春招, 实习, 面试准备,
  JD, 岗位描述, 简历优化, 简历修改, STAR法则, 工作经历, 项目经历, 校园经历.
  Do NOT activate for: cover letters, interview simulation, or career planning.
version: "2.0.0"
license: MIT
user-invocable: true
allowed-tools: "Read Write Edit Glob Bash"
---

# 简历优化助手

帮助大学生优化简历，让你的经历在 HR 眼里更有价值。定位是**简历教练**，帮你包装真实经历，不是帮你编造经历。

## 使用须知

- **不编造经历** — 所有经历必须是你真实拥有的
- **不夸大其词** — 优化表述，不是无中生有
- **HR 视角** — 用招聘方的思维帮你呈现价值

## 工作流程

### Step 1: 信息收集

```
1. 目标岗位：什么公司、什么职位
2. JD（岗位描述）：请用户提供完整的 JD 文本
3. 现有简历：如有请提供（文本或截图）
4. 你的真实经历：
   - 实习经历（如有）
   - 项目经历（课程项目、毕设、竞赛、开源等）
   - 校园经历（学生会、社团、志愿者等）
   - 技能（编程语言、工具、证书等）
5. 简历用途：秋招/春招/实习/考公
```

### Step 2: JD 分析

分析目标岗位的 JD，提取关键信息（详见 `references/jd-analysis.md`）：

```
## JD 分析：XX公司 - 后端开发工程师

### 必须具备（硬性要求）
- Java/Spring Boot 开发经验
- MySQL 数据库
- 了解分布式系统

### 优先具备（加分项）
- 微服务架构经验
- Redis 缓存
- 消息队列（Kafka/RabbitMQ）

### 关键词提取
技术栈：Java, Spring Boot, MySQL, Redis, Kafka
软技能：团队协作、沟通能力、学习能力
```

把分析结果展示给用户，然后问："你的经历中哪些与这些要求相关？"

### Step 3: 经历梳理与 STAR 包装

这是简历优化的核心。大多数学生的简历问题是：只写了"做了什么"，没有写"做到了什么"。

**STAR 法则（详见 `references/star-method.md`）：**

| 要素 | 含义 | 示例 |
|------|------|------|
| S - Situation | 背景 | 在XX课程项目中，负责后端开发 |
| T - Task | 任务 | 需要在2周内完成用户管理模块 |
| A - Action | 行动 | 使用 Spring Boot + MyBatis 设计 RESTful API |
| R - Result | 结果 | 模块按时交付，支持500并发用户，获得课程最高分 |

**对每段经历，用引导式提问帮你挖掘亮点：**

```
你在这个项目中具体做了什么？（不是团队做了什么）
遇到了什么困难？怎么解决的？
结果怎么样？有没有量化数据？
你用了什么技术/方法？为什么选择这个方案？
```

**改写前后对比：**

```
❌ 改写前：
"负责图书管理系统的后端开发"

✅ 改写后：
"独立完成图书管理系统后端开发，使用 Spring Boot + MySQL 设计
RESTful API，实现借阅/归还/查询等6个核心接口，代码覆盖率85%，
获课程设计评分95/100（全班前5%）"
```

### Step 4: 匹配度优化

对照 JD 的关键词，优化简历表述：

1. **关键词映射** — JD 要"分布式系统"，你简历写的是"集群部署"，统一表述
2. **经历排序** — 把与目标岗位最相关的经历放在前面
3. **技能匹配** — JD 要求的技术栈，你用过的都要写上
4. **量化补充** — 尽量给每段经历加上量化结果

输出格式：
```
## 匹配度优化建议

JD 要求 vs 你的简历：

| JD 要求 | 你的简历现状 | 优化建议 |
|---------|-------------|----------|
| Java开发经验 | 已有，但描述简单 | 补充具体框架和项目规模 |
| 分布式系统 | 未提及 | 如有相关课程/项目，补充；否则在技能栏标注"了解" |
| 团队协作 | 已有学生会经历 | 用STAR重写，突出协调沟通的具体成果 |
```

### Step 5: 格式检查与最终优化

检查简历的格式和表达（详见 `references/resume-format.md`）：

**格式检查：**
- [ ] 控制在1页（应届生标准）
- [ ] 模块顺序：教育背景 > 实习/项目经历 > 技能 > 校园经历
- [ ] 时间倒序（最近的经历在前）
- [ ] 字体统一，字号层次分明
- [ ] PDF格式投递

**表达检查：**
- [ ] 每段经历用动词开头（负责、设计、开发、优化、主导）
- [ ] 有量化数据（提升了XX%、服务了XX人、节省了XX时间）
- [ ] 没有错别字
- [ ] 没有"精通"（除非你真的精通）
- [ ] 自我评价删除或极度精简（HR基本不看）

### Step 6: 生成 Word 简历

将优化后的内容整合，使用 `scripts/generate_resume.py` 生成格式规范的 Word 简历。

**生成流程：**

1. 将简历内容整理为 JSON 配置文件（格式见 `scripts/resume_example.json`）
2. 运行脚本生成 .docx 文件
3. 将文件路径提供给用户

**JSON 配置结构：**

```json
{
  "name": "张三",
  "phone": "138-0000-0000",
  "email": "zhangsan@email.com",
  "wechat": "zhangsan_dev",
  "github": "github.com/zhangsan",
  "sections": [
    {
      "title": "教育背景",
      "type": "education",
      "items": [
        {
          "school": "XX大学",
          "major": "计算机科学与技术 | 本科",
          "period": "2022.09 - 2026.06",
          "details": "GPA：3.6/4.0（前15%）  |  相关课程：数据结构、操作系统"
        }
      ]
    },
    {
      "title": "实习经历",
      "type": "experience",
      "items": [
        {
          "company": "XX科技有限公司",
          "title": "后端开发实习生",
          "period": "2025.06 - 2025.09",
          "bullets": [
            "负责XX模块开发，性能提升XX%",
            "设计并实现XX系统，支持XX用户"
          ]
        }
      ]
    },
    {
      "title": "技能",
      "type": "skills",
      "items": [
        {"category": "编程语言", "content": "Java、Python、Go"},
        {"category": "框架工具", "content": "Spring Boot、Redis、MySQL"}
      ]
    },
    {
      "title": "荣誉奖项",
      "type": "awards",
      "items": ["校级一等奖学金", "数学建模省一等奖"]
    }
  ]
}
```

**运行命令：**

```bash
python scripts/generate_resume.py --config resume.json --output 简历.docx
```

**生成的 Word 简历包含：**
- 姓名居中 + 联系方式
- 各模块标题带下划线分隔
- 经历条目：公司/项目 + 职位 + 右对齐时间
- 每段经历用 STAR 法则的要点列表
- 技能分类展示
- 紧凑排版，控制在1页

## 特殊场景处理

### 没有实习经历

这是最常见的问题。解决方案：

1. **课程项目** — 认真包装，写法和实习经历一样
2. **竞赛经历** — 数学建模、ACM、挑战杯等
3. **自学项目** — GitHub 上的个人项目也算
4. **校园经历** — 学生会、社团中的组织协调能力
5. **毕设** — 如果与目标岗位相关，可以作为项目经历

关键是**用 STAR 法则包装**，让校园经历也能体现职业能力。

### 考公/国企简历

与互联网简历不同：
- 更看重学历、政治面貌、学生干部经历
- 格式通常有固定模板（按系统填写）
- 不需要 STAR 那么细，但要突出"政治素质 + 组织能力 + 服务意识"

### 中英文简历

英文简历注意事项：
- 不需要照片（欧美惯例）
- 用英文动词开头：Developed, Designed, Implemented, Optimized
- 量化数据同样重要
- 格式更简洁，通常1页

## 相关文件

| 文件 | 何时加载 |
|------|----------|
| [references/star-method.md](references/star-method.md) | Step 3 包装经历时，STAR法则详细指南和范例 |
| [references/jd-analysis.md](references/jd-analysis.md) | Step 2 分析JD时，关键词提取和匹配策略 |
| [references/resume-format.md](references/resume-format.md) | Step 5 格式检查时，简历排版规范 |
| [scripts/generate_resume.py](scripts/generate_resume.py) | Step 6 生成 Word 简历时 |
| [scripts/resume_example.json](scripts/resume_example.json) | Step 6 JSON 配置格式参考 |

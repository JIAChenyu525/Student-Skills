"""生成 README 配图"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# 中文字体
import matplotlib.font_manager as fm
candidates = ['SimSun', 'SimHei', 'Microsoft YaHei', 'STSong', 'STHeiti']
available = {f.name for f in fm.fontManager.ttflist}
CN = next((n for n in candidates if n in available), 'sans-serif')

plt.rcParams.update({
    'font.sans-serif': [CN, 'DejaVu Sans'],
    'axes.unicode_minus': False,
    'figure.dpi': 200,
})

OUT = 'D:/Student Skills/docs/images'


def draw_rounded_box(ax, x, y, w, h, text, color='#4472C4', text_color='white', fontsize=11):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle="round,pad=0.1", facecolor=color,
                         edgecolor='none', alpha=0.9)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            color=text_color, fontweight='bold')


def draw_arrow(ax, x1, y1, x2, y2, color='#666'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.5))


# ============================================================
# 1. 项目总览图：三个 Skill 的关系
# ============================================================
def generate_overview():
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # 中心：Student Skills
    draw_rounded_box(ax, 7, 3.5, 3.5, 1.2, 'Student Skills\nAI Skills 生态',
                     color='#2F5496', fontsize=14)

    # 三个技能
    skills = [
        (2.5, 6, '论文写作助手\npaper-writer', '#4472C4'),
        (7, 6, '实验报告助手\nlab-report', '#ED7D31'),
        (11.5, 6, '简历优化助手\nresume-optimizer', '#70AD47'),
    ]
    for x, y, text, color in skills:
        draw_rounded_box(ax, x, y, 3, 1, text, color=color, fontsize=11)
        draw_arrow(ax, x, y - 0.5, 7, 4.1)

    # 输出
    draw_rounded_box(ax, 7, 1, 3, 0.8, '格式规范的 Word 文档',
                     color='#C00000', fontsize=12)
    draw_arrow(ax, 7, 2.9, 7, 1.4, color='#C00000')

    # 底部标签
    tags = [
        (2.5, 0.3, '大纲 / 写作 / 图表 / 格式 / 降重', '#4472C4'),
        (7, 0.3, '数据 / 误差 / 三线表 / 公式', '#ED7D31'),
        (11.5, 0.3, 'JD分析 / STAR / 匹配度 / 排版', '#70AD47'),
    ]
    for x, y, text, color in tags:
        ax.text(x, y, text, ha='center', va='center', fontsize=8, color=color)

    plt.tight_layout()
    fig.savefig(f'{OUT}/overview.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print('overview.png done')


# ============================================================
# 2. 工作流图
# ============================================================
def generate_workflow():
    fig, ax = plt.subplots(figsize=(15, 4))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 4)
    ax.axis('off')

    steps = [
        ('需求收集', '#4472C4'),
        ('结构拆解', '#5B9BD5'),
        ('逐段写作', '#ED7D31'),
        ('图表生成', '#FFC000'),
        ('格式检查', '#70AD47'),
        ('Word输出', '#C00000'),
    ]

    n = len(steps)
    w = 1.8
    gap = (14 - n * w) / (n + 1)

    for i, (label, color) in enumerate(steps):
        x = gap + i * (w + gap) + w / 2
        draw_rounded_box(ax, x, 2, w, 1.2, f'Step {i+1}\n{label}',
                         color=color, fontsize=10)
        if i < n - 1:
            next_x = gap + (i + 1) * (w + gap) + w / 2
            draw_arrow(ax, x + w/2, 2, next_x - w/2, 2, color='#999')

    ax.text(7.5, 0.5, '每一步都有明确的输入输出，不跳步、不一次性输出全文',
            ha='center', fontsize=10, color='#666', style='italic')

    plt.tight_layout()
    fig.savefig(f'{OUT}/workflow.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print('workflow.png done')


# ============================================================
# 3. 痛点 → 解决方案 图
# ============================================================
def generate_pain_points():
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    items = [
        {
            'title': '论文写作',
            'problems': ['格式反复改到崩溃', '文献综述写不出来', '查重率居高不下', '参考文献格式对不上'],
            'solutions': ['自动排版 + 格式检查', '结构化大纲引导', '逐段降重建议', 'GB/T 7714 自动整理'],
            'color': '#4472C4',
        },
        {
            'title': '实验报告',
            'problems': ['数据不知道怎么处理', '分析只会写"结果正确"', '三线表排不来', '每学期写3-5个'],
            'solutions': ['误差分析 + 有效数字', '四步分析框架', '三线表自动生成', '模板复用一次搞定'],
            'color': '#ED7D31',
        },
        {
            'title': '简历优化',
            'problems': ['没有实习经历', '不会用STAR法则', '简历投出去没回音', 'JD看不懂'],
            'solutions': ['校园经历也能包装', '引导式STAR改写', 'JD关键词匹配优化', '匹配度量化评分'],
            'color': '#70AD47',
        },
    ]

    for idx, item in enumerate(items):
        ax = axes[idx]
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')

        # 标题
        ax.text(5, 9.3, item['title'], ha='center', fontsize=16,
                fontweight='bold', color=item['color'])

        # 痛点
        box = FancyBboxPatch((0.5, 5.2), 9, 3.5, boxstyle="round,pad=0.2",
                             facecolor='#FFF2F2', edgecolor='#FFCCCC', linewidth=1.5)
        ax.add_patch(box)
        ax.text(5, 8.3, '痛点', ha='center', fontsize=11, fontweight='bold', color='#CC0000')
        for i, p in enumerate(item['problems']):
            ax.text(5, 7.5 - i * 0.7, f'  {p}', ha='center', fontsize=9, color='#8B0000')

        # 箭头
        ax.annotate('', xy=(5, 4.8), xytext=(5, 5.2),
                    arrowprops=dict(arrowstyle='->', color=item['color'], lw=2.5))

        # 解决方案
        box2 = FancyBboxPatch((0.5, 0.8), 9, 3.5, boxstyle="round,pad=0.2",
                              facecolor='#F2FFF2', edgecolor='#CCFFCC', linewidth=1.5)
        ax.add_patch(box2)
        ax.text(5, 3.9, '解决方案', ha='center', fontsize=11, fontweight='bold', color='#006600')
        for i, s in enumerate(item['solutions']):
            ax.text(5, 3.1 - i * 0.7, f'  {s}', ha='center', fontsize=9, color='#004400')

    plt.tight_layout()
    fig.savefig(f'{OUT}/pain_points.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print('pain_points.png done')


# ============================================================
# 4. Word 输出格式展示
# ============================================================
def generate_word_format():
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # 模拟 Word 页面
    page = FancyBboxPatch((1, 0.5), 8, 6, boxstyle="round,pad=0.1",
                          facecolor='white', edgecolor='#CCCCCC', linewidth=2)
    ax.add_patch(page)

    # 封面区域
    ax.text(5, 6, 'XX大学', ha='center', fontsize=14, fontweight='bold', color='#2F5496')
    ax.text(5, 5.5, '本科毕业设计（论文）', ha='center', fontsize=11, color='#2F5496')
    ax.text(5, 4.8, '基于深度学习的图像分类方法研究', ha='center', fontsize=12,
            fontweight='bold')

    # 分隔线
    ax.plot([2, 8], [4.3, 4.3], color='#CCCCCC', linewidth=0.5)

    # 模拟正文
    ax.text(1.5, 3.9, '第1章 绪论', ha='left', fontsize=10, fontweight='bold', color='#2F5496')
    ax.text(1.5, 3.4, '    图像分类是计算机视觉领域最基础的任务之一，其目标是将输入',
            ha='left', fontsize=7, color='#333')
    ax.text(1.5, 3.0, '图像分配到预定义的类别中。近年来，随着深度学习技术的快速发',
            ha='left', fontsize=7, color='#333')
    ax.text(1.5, 2.6, '展，基于卷积神经网络的方法在各类基准数据集上不断刷新记录。',
            ha='left', fontsize=7, color='#333')

    # 模拟图表
    chart = FancyBboxPatch((2.5, 1.2), 5, 1.2, boxstyle="round,pad=0.05",
                           facecolor='#F0F4FF', edgecolor='#4472C4', linewidth=1)
    ax.add_patch(chart)
    ax.text(5, 1.8, '图表自动嵌入', ha='center', fontsize=9, color='#4472C4')

    # 标注
    labels = [
        (9.5, 6, '封面', '#2F5496'),
        (9.5, 3.9, '正文段落', '#333'),
        (9.5, 1.8, '图表', '#4472C4'),
    ]
    for x, y, text, color in labels:
        ax.annotate(text, xy=(x, y), xytext=(x + 0.3, y),
                    fontsize=9, color=color, fontweight='bold',
                    arrowprops=dict(arrowstyle='<-', color=color, lw=1))

    # 右侧格式标注
    specs = [
        '宋体 小四号',
        '1.5 倍行距',
        '首行缩进 2 字符',
        '三线表格式',
        'GB/T 7714 参考文献',
    ]
    for i, s in enumerate(specs):
        y = 0.3 + (len(specs) - 1 - i) * 0.15
        # not enough space, skip

    plt.tight_layout()
    fig.savefig(f'{OUT}/word_format.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print('word_format.png done')


# ============================================================
# 5. 功能对比表
# ============================================================
def generate_comparison():
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis('off')

    headers = ['功能特性', 'paper-writer', 'lab-report', 'resume-optimizer']
    rows = [
        ['需求收集', 'Y', 'Y', 'Y'],
        ['分步引导', 'Y', 'Y', 'Y'],
        ['图表生成', 'Y', 'Y', '-'],
        ['表格排版', 'Y', 'Y (三线表)', 'Y'],
        ['格式检查', 'Y', 'Y', 'Y'],
        ['Word 输出', 'Y', 'Y', 'Y'],
        ['参考文献', 'Y (GB/T 7714)', '-', '-'],
        ['STAR 包装', '-', '-', 'Y'],
        ['降重建议', 'Y', '-', '-'],
    ]

    col_w = [3, 2.5, 2.5, 3]
    col_x = [0.5]
    for w in col_w[:-1]:
        col_x.append(col_x[-1] + w)

    # 表头
    for i, h in enumerate(headers):
        box = FancyBboxPatch((col_x[i], 4.3), col_w[i], 0.5,
                             boxstyle="square,pad=0", facecolor='#2F5496', edgecolor='white')
        ax.add_patch(box)
        ax.text(col_x[i] + col_w[i]/2, 4.55, h, ha='center', va='center',
                fontsize=10, fontweight='bold', color='white')

    # 数据行
    colors = ['#F8F9FA', '#FFFFFF']
    for r_idx, row in enumerate(rows):
        y = 3.8 - r_idx * 0.45
        bg = colors[r_idx % 2]
        for c_idx, val in enumerate(row):
            box = FancyBboxPatch((col_x[c_idx], y), col_w[c_idx], 0.45,
                                 boxstyle="square,pad=0", facecolor=bg, edgecolor='#E0E0E0')
            ax.add_patch(box)
            color = '#333'
            if c_idx > 0:
                if val.startswith('Y'):
                    color = '#2E7D32'
                elif val == '-':
                    color = '#999'
            ax.text(col_x[c_idx] + col_w[c_idx]/2, y + 0.22, val,
                    ha='center', va='center', fontsize=9, color=color,
                    fontweight='bold' if c_idx == 0 else 'normal')

    plt.tight_layout()
    fig.savefig(f'{OUT}/comparison.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close(fig)
    print('comparison.png done')


# ============================================================
# Run all
# ============================================================
if __name__ == '__main__':
    generate_overview()
    generate_workflow()
    generate_pain_points()
    generate_word_format()
    generate_comparison()
    print('\nAll images generated!')

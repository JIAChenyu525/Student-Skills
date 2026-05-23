"""
论文 Word 文档生成器
用于将论文内容生成为格式规范的 .docx 文件。

用法：
  python generate_paper.py                    # 使用默认示例生成
  python generate_paper.py --config paper.json # 使用配置文件生成

依赖：pip install python-docx matplotlib
"""

import argparse
import json
import os
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# ============================================================
# 中文字体配置
# ============================================================

def get_chinese_font():
    """检测系统中可用的中文字体"""
    candidates = ['SimSun', 'SimHei', 'Microsoft YaHei', 'STSong', 'STHeiti']
    available = {f.name for f in fm.fontManager.ttflist}
    for name in candidates:
        if name in available:
            return name
    return 'sans-serif'

CN_FONT = get_chinese_font()

plt.rcParams.update({
    'font.sans-serif': [CN_FONT, 'DejaVu Sans'],
    'axes.unicode_minus': False,
    'figure.dpi': 150,
})

# ============================================================
# 样式常量
# ============================================================

# 字体名称
FONT_SONG = '宋体'        # 正文
FONT_HEI = '黑体'         # 标题
FONT_TIMES = 'Times New Roman'  # 英文/数字

# 字号映射（号 → 磅）
SIZES = {
    '初号': 42, '小初': 36,
    '一号': 26, '小一': 24,
    '二号': 22, '小二': 18,
    '三号': 16, '小三': 15,
    '四号': 14, '小四': 12,
    '五号': 10.5, '小五': 9,
}


# ============================================================
# 工具函数
# ============================================================

def set_run_font(run, cn_font=FONT_SONG, en_font=FONT_TIMES, size=SIZES['小四'],
                 bold=False, italic=False, color=None):
    """设置 run 的字体属性"""
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    # 中文字体
    run.font.name = en_font
    r = run._element
    r.rPr.rFonts.set(qn('w:eastAsia'), cn_font)


def set_paragraph_spacing(paragraph, before=0, after=0, line_spacing=1.5,
                          first_line_indent=None):
    """设置段落间距和缩进"""
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line_spacing
    if first_line_indent is not None:
        pf.first_line_indent = Pt(first_line_indent)


def add_heading_styled(doc, text, level=1):
    """添加带样式的标题"""
    p = doc.add_paragraph()

    if level == 0:  # 章标题：黑体三号居中
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_spacing(p, before=24, after=18, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['三号'], bold=True)
    elif level == 1:  # 节标题：黑体四号
        set_paragraph_spacing(p, before=18, after=12, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['四号'], bold=True)
    elif level == 2:  # 小节标题：黑体小四
        set_paragraph_spacing(p, before=12, after=6, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)

    return p


def add_body_paragraph(doc, text, first_indent=True):
    """添加正文段落（宋体小四，首行缩进2字符，1.5倍行距）"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    indent = SIZES['小四'] * 2 if first_indent else None
    set_paragraph_spacing(p, line_spacing=1.5, first_line_indent=indent)
    run = p.add_run(text)
    set_run_font(run, size=SIZES['小四'])
    return p


def add_abstract(doc, title, content, keywords):
    """添加摘要"""
    add_heading_styled(doc, title, level=0)
    add_body_paragraph(doc, content)
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=6, line_spacing=1.5)
    run_label = p.add_run('关键词：')
    set_run_font(run_label, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)
    run_content = p.add_run(keywords)
    set_run_font(run_content, size=SIZES['小四'])


def add_figure(doc, image_path, caption, width=Inches(5)):
    """插入图片并添加图题"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(image_path, width=width)

    # 图题：宋体五号居中
    cap_p = doc.add_paragraph()
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(cap_p, before=3, after=6)
    run_cap = cap_p.add_run(caption)
    set_run_font(run_cap, size=SIZES['五号'])


def add_table(doc, headers, rows, caption=None):
    """插入三线表"""
    if caption:
        cap_p = doc.add_paragraph()
        cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_spacing(cap_p, before=6, after=3)
        run_cap = cap_p.add_run(caption)
        set_run_font(run_cap, size=SIZES['五号'])

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # 表头
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['五号'], bold=True)

    # 数据行
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(str(val))
            set_run_font(run, size=SIZES['五号'])

    # 三线表样式
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml('<w:tblPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>')
    borders = parse_xml(
        '<w:tblBorders %s>'
        '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>' % nsdecls('w')
    )
    tblPr.append(borders)

    return table


def add_references(doc, refs):
    """添加参考文献列表"""
    add_heading_styled(doc, '参考文献', level=0)
    for i, ref in enumerate(refs, 1):
        p = doc.add_paragraph()
        set_paragraph_spacing(p, line_spacing=1.5)
        run = p.add_run(f'[{i}] {ref}')
        set_run_font(run, size=SIZES['五号'])


def add_acknowledgement(doc, text):
    """添加致谢"""
    add_heading_styled(doc, '致谢', level=0)
    add_body_paragraph(doc, text)


def setup_page(doc, top=2.5, bottom=2.5, left=3.0, right=2.5):
    """设置页面边距（单位：cm）"""
    section = doc.sections[0]
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


def add_page_break(doc):
    """添加分页符"""
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(docx.enum.text.WD_BREAK.PAGE)


# ============================================================
# 图表生成工具
# ============================================================

def generate_bar_chart(data, title, xlabel, ylabel, save_path, figsize=(8, 5)):
    """生成柱状图"""
    fig, ax = plt.subplots(figsize=figsize)
    bars = ax.bar(data['labels'], data['values'], color='#4472C4', edgecolor='white')
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    # 在柱子上方标注数值
    for bar, val in zip(bars, data['values']):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f'{val}', ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    return save_path


def generate_line_chart(data, title, xlabel, ylabel, save_path, figsize=(8, 5)):
    """生成折线图"""
    fig, ax = plt.subplots(figsize=figsize)
    for series in data['series']:
        ax.plot(data['x'], series['values'], marker='o', label=series['label'],
                linewidth=2, markersize=5)
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')
    ax.legend()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    return save_path


def generate_pie_chart(data, title, save_path, figsize=(7, 7)):
    """生成饼图"""
    fig, ax = plt.subplots(figsize=figsize)
    colors = ['#4472C4', '#ED7D31', '#A5A5A5', '#FFC000', '#5B9BD5', '#70AD47']
    wedges, texts, autotexts = ax.pie(
        data['values'], labels=data['labels'], autopct='%1.1f%%',
        colors=colors[:len(data['labels'])], startangle=90, pctdistance=0.85
    )
    for t in autotexts:
        t.set_fontsize(9)
    ax.set_title(title, fontsize=13, fontweight='bold')
    plt.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    return save_path


def generate_scatter_chart(data, title, xlabel, ylabel, save_path,
                           fit_line=False, figsize=(8, 5)):
    """生成散点图"""
    fig, ax = plt.subplots(figsize=figsize)
    ax.scatter(data['x'], data['y'], c='#4472C4', s=30, alpha=0.7, edgecolors='white')
    if fit_line and len(data['x']) > 1:
        import numpy as np
        z = np.polyfit(data['x'], data['y'], 1)
        p = np.poly1d(z)
        x_line = sorted(data['x'])
        ax.plot(x_line, p(x_line), '--', color='#ED7D31', linewidth=1.5,
                label=f'y = {z[0]:.4f}x + {z[1]:.4f}')
        ax.legend()
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    return save_path


# ============================================================
# 主函数：从 JSON 配置生成论文
# ============================================================

def generate_paper(config, output_path):
    """从配置字典生成完整论文"""
    doc = Document()
    setup_page(doc)

    # --- 封面 ---
    if 'cover' in config:
        cover = config['cover']
        for _ in range(4):
            doc.add_paragraph()  # 空行

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(cover.get('school', 'XX大学'))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['小初'], bold=True)

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(cover.get('type', '本科毕业设计（论文）'))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['一号'], bold=True)

        doc.add_paragraph()  # 空行

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(cover.get('title', ''))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['二号'], bold=True)

        for _ in range(3):
            doc.add_paragraph()

        info_items = [
            ('学    院', cover.get('college', '')),
            ('专    业', cover.get('major', '')),
            ('学生姓名', cover.get('author', '')),
            ('学    号', cover.get('student_id', '')),
            ('指导教师', cover.get('advisor', '')),
            ('完成日期', cover.get('date', '')),
        ]
        for label, value in info_items:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(f'{label}：{value}')
            set_run_font(run, size=SIZES['三号'])

        doc.add_page_break()

    # --- 中文摘要 ---
    if 'abstract_cn' in config:
        ac = config['abstract_cn']
        add_abstract(doc, '摘　要', ac['content'], ac['keywords'])
        doc.add_page_break()

    # --- 英文摘要 ---
    if 'abstract_en' in config:
        ae = config['abstract_en']
        add_abstract(doc, 'Abstract', ae['content'], ae['keywords'])
        doc.add_page_break()

    # --- 目录占位 ---
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('目　录')
    set_run_font(run, cn_font=FONT_HEI, size=SIZES['三号'], bold=True)
    p2 = doc.add_paragraph()
    run2 = p2.add_run('（请在 Word 中插入自动目录：引用 → 目录 → 自动目录）')
    set_run_font(run2, size=SIZES['小四'], color=(128, 128, 128))
    doc.add_page_break()

    # --- 正文各章 ---
    for chapter in config.get('chapters', []):
        add_heading_styled(doc, chapter['title'], level=0)

        for section in chapter.get('sections', []):
            add_heading_styled(doc, section['title'], level=1)

            for item in section.get('content', []):
                item_type = item.get('type', 'text')

                if item_type == 'text':
                    # 正文段落
                    add_body_paragraph(doc, item['text'])

                elif item_type == 'figure':
                    # 插入图表
                    if os.path.exists(item['path']):
                        w = Inches(item.get('width', 5))
                        add_figure(doc, item['path'], item['caption'], width=w)

                elif item_type == 'table':
                    # 插入表格
                    add_table(doc, item['headers'], item['rows'],
                              caption=item.get('caption'))

                elif item_type == 'formula':
                    # 公式（居中显示）
                    p = doc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    set_paragraph_spacing(p, before=6, after=6)
                    run = p.add_run(item['formula'])
                    set_run_font(run, en_font=FONT_TIMES, size=SIZES['五号'])
                    if 'label' in item:
                        run2 = p.add_run(f'    ({item["label"]})')
                        set_run_font(run2, en_font=FONT_TIMES, size=SIZES['五号'])

            # 小节标题（level 2）
            for subsection in section.get('subsections', []):
                add_heading_styled(doc, subsection['title'], level=2)
                for item in subsection.get('content', []):
                    if item.get('type') == 'text':
                        add_body_paragraph(doc, item['text'])

    # --- 参考文献 ---
    if 'references' in config:
        doc.add_page_break()
        add_references(doc, config['references'])

    # --- 致谢 ---
    if 'acknowledgement' in config:
        doc.add_page_break()
        add_acknowledgement(doc, config['acknowledgement'])

    # 保存
    doc.save(output_path)
    print(f'论文已生成：{output_path}')
    return output_path


# ============================================================
# 命令行入口
# ============================================================

def main():
    parser = argparse.ArgumentParser(description='论文 Word 文档生成器')
    parser.add_argument('--config', '-c', type=str, help='JSON 配置文件路径')
    parser.add_argument('--output', '-o', type=str, default='论文.docx', help='输出文件路径')
    args = parser.parse_args()

    if args.config:
        with open(args.config, 'r', encoding='utf-8') as f:
            config = json.load(f)
        generate_paper(config, args.output)
    else:
        print('用法：python generate_paper.py --config paper.json --output 论文.docx')
        print('配置文件格式参考：paper_example.json')


if __name__ == '__main__':
    main()

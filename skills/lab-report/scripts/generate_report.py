"""
实验报告 Word 文档生成器
将实验报告内容生成为格式规范的 .docx 文件。

用法：
  python generate_report.py --config report.json --output 实验报告.docx

依赖：pip install python-docx matplotlib
"""

import argparse
import json
import os
import sys

from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# ============================================================
# 中文字体
# ============================================================

def get_chinese_font():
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
# 字体常量
# ============================================================

FONT_SONG = '宋体'
FONT_HEI = '黑体'
FONT_TIMES = 'Times New Roman'

SIZES = {
    '三号': 16, '小三': 15, '四号': 14, '小四': 12,
    '五号': 10.5, '小五': 9,
}


# ============================================================
# 工具函数（与 paper-writer 共享逻辑）
# ============================================================

def set_run_font(run, cn_font=FONT_SONG, en_font=FONT_TIMES, size=SIZES['小四'],
                 bold=False, italic=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        from docx.shared import RGBColor
        run.font.color.rgb = RGBColor(*color)
    run.font.name = en_font
    r = run._element
    r.rPr.rFonts.set(qn('w:eastAsia'), cn_font)


def set_paragraph_spacing(paragraph, before=0, after=0, line_spacing=1.5,
                          first_line_indent=None):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line_spacing
    if first_line_indent is not None:
        pf.first_line_indent = Pt(first_line_indent)


def add_heading_styled(doc, text, level=0):
    p = doc.add_paragraph()
    if level == 0:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_spacing(p, before=18, after=12, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['三号'], bold=True)
    elif level == 1:
        set_paragraph_spacing(p, before=12, after=6, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['四号'], bold=True)
    elif level == 2:
        set_paragraph_spacing(p, before=8, after=4, line_spacing=1.5)
        run = p.add_run(text)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)
    return p


def add_body_paragraph(doc, text, first_indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    indent = SIZES['小四'] * 2 if first_indent else None
    set_paragraph_spacing(p, line_spacing=1.5, first_line_indent=indent)
    run = p.add_run(text)
    set_run_font(run, size=SIZES['小四'])
    return p


def add_figure(doc, image_path, caption, width=Inches(5)):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(image_path, width=width)
    cap_p = doc.add_paragraph()
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(cap_p, before=3, after=6)
    run_cap = cap_p.add_run(caption)
    set_run_font(run_cap, size=SIZES['五号'])


def add_table(doc, headers, rows, caption=None):
    if caption:
        cap_p = doc.add_paragraph()
        cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_spacing(cap_p, before=6, after=3)
        run_cap = cap_p.add_run(caption)
        set_run_font(run_cap, size=SIZES['五号'])

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['五号'], bold=True)

    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(str(val))
            set_run_font(run, size=SIZES['五号'])

    # 三线表
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(
        '<w:tblPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'
    )
    borders = parse_xml(
        '<w:tblBorders %s>'
        '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>' % nsdecls('w')
    )
    tblPr.append(borders)
    return table


def setup_page(doc, top=2.5, bottom=2.5, left=3.0, right=2.5):
    section = doc.sections[0]
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


# ============================================================
# 图表生成
# ============================================================

def generate_bar_chart(data, title, xlabel, ylabel, save_path, figsize=(8, 5)):
    fig, ax = plt.subplots(figsize=figsize)
    bars = ax.bar(data['labels'], data['values'], color='#4472C4', edgecolor='white')
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for bar, val in zip(bars, data['values']):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f'{val}', ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    return save_path


def generate_line_chart(data, title, xlabel, ylabel, save_path, figsize=(8, 5)):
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


def generate_scatter_chart(data, title, xlabel, ylabel, save_path,
                           fit_line=False, figsize=(8, 5)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.scatter(data['x'], data['y'], c='#4472C4', s=30, alpha=0.7, edgecolors='white')
    if fit_line and len(data['x']) > 1:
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


def generate_error_bar_chart(data, title, xlabel, ylabel, save_path, figsize=(8, 5)):
    """生成带误差棒的柱状图"""
    fig, ax = plt.subplots(figsize=figsize)
    x = range(len(data['labels']))
    ax.bar(x, data['values'], yerr=data['errors'], capsize=5,
           color='#4472C4', edgecolor='white', alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels(data['labels'])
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
# 报告生成
# ============================================================

def generate_report(config, output_path):
    doc = Document()
    setup_page(doc)

    # --- 封面 ---
    if 'cover' in config:
        c = config['cover']
        for _ in range(3):
            doc.add_paragraph()

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(c.get('school', 'XX大学'))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['三号'], bold=True)

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(c.get('type', '实验报告'))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['三号'], bold=True)

        for _ in range(2):
            doc.add_paragraph()

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(c.get('title', ''))
        set_run_font(run, cn_font=FONT_HEI, size=SIZES['小三'], bold=True)

        for _ in range(3):
            doc.add_paragraph()

        info_items = [
            ('课程名称', c.get('course', '')),
            ('实验名称', c.get('experiment', '')),
            ('学生姓名', c.get('author', '')),
            ('学    号', c.get('student_id', '')),
            ('班    级', c.get('class_name', '')),
            ('指导教师', c.get('advisor', '')),
            ('实验日期', c.get('date', '')),
        ]
        for label, value in info_items:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(f'{label}：{value}')
            set_run_font(run, size=SIZES['四号'])

        doc.add_page_break()

    # --- 正文各部分 ---
    for section in config.get('sections', []):
        sec_type = section.get('type', 'text')
        title = section.get('title', '')

        if title:
            add_heading_styled(doc, title, level=0)

        if sec_type == 'text':
            for para in section.get('paragraphs', []):
                add_body_paragraph(doc, para)

        elif sec_type == 'data_table':
            # 原始数据表格
            for item in section.get('content', []):
                if item.get('type') == 'text':
                    add_body_paragraph(doc, item['text'])
                elif item.get('type') == 'table':
                    add_table(doc, item['headers'], item['rows'],
                              caption=item.get('caption'))
                elif item.get('type') == 'figure':
                    if os.path.exists(item['path']):
                        add_figure(doc, item['path'], item['caption'],
                                   width=Inches(item.get('width', 5)))

        elif sec_type == 'analysis':
            # 数据分析部分
            for item in section.get('content', []):
                if item.get('type') == 'text':
                    add_body_paragraph(doc, item['text'])
                elif item.get('type') == 'formula':
                    p = doc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    set_paragraph_spacing(p, before=6, after=6)
                    run = p.add_run(item['formula'])
                    set_run_font(run, en_font=FONT_TIMES, size=SIZES['五号'])
                    if 'label' in item:
                        run2 = p.add_run(f'    ({item["label"]})')
                        set_run_font(run2, en_font=FONT_TIMES, size=SIZES['五号'])
                elif item.get('type') == 'table':
                    add_table(doc, item['headers'], item['rows'],
                              caption=item.get('caption'))
                elif item.get('type') == 'figure':
                    if os.path.exists(item['path']):
                        add_figure(doc, item['path'], item['caption'],
                                   width=Inches(item.get('width', 5)))

        elif sec_type == 'conclusion':
            for para in section.get('paragraphs', []):
                add_body_paragraph(doc, para)

    # 保存
    doc.save(output_path)
    print(f'实验报告已生成：{output_path}')
    return output_path


# ============================================================
# 命令行入口
# ============================================================

def main():
    parser = argparse.ArgumentParser(description='实验报告 Word 文档生成器')
    parser.add_argument('--config', '-c', type=str, help='JSON 配置文件路径')
    parser.add_argument('--output', '-o', type=str, default='实验报告.docx', help='输出文件路径')
    args = parser.parse_args()

    if args.config:
        with open(args.config, 'r', encoding='utf-8') as f:
            config = json.load(f)
        generate_report(config, args.output)
    else:
        print('用法：python generate_report.py --config report.json --output 实验报告.docx')
        print('配置文件格式参考：report_example.json')


if __name__ == '__main__':
    main()

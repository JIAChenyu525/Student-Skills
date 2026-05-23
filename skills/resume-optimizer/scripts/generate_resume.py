"""
简历 Word 文档生成器
将简历内容生成为格式规范的 .docx 文件。

用法：
  python generate_resume.py --config resume.json --output 简历.docx

依赖：pip install python-docx
"""

import argparse
import json
import os

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# ============================================================
# 字体常量
# ============================================================

FONT_SONG = '宋体'
FONT_HEI = '黑体'
FONT_TIMES = 'Times New Roman'
FONT_YAHEI = '微软雅黑'

SIZES = {
    '小初': 36, '一号': 26, '小一': 24,
    '二号': 22, '小二': 18, '三号': 16,
    '小三': 15, '四号': 14, '小四': 12,
    '五号': 10.5, '小五': 9,
}


# ============================================================
# 工具函数
# ============================================================

def set_run_font(run, cn_font=FONT_SONG, en_font=FONT_TIMES, size=SIZES['小四'],
                 bold=False, italic=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    run.font.name = en_font
    r = run._element
    r.rPr.rFonts.set(qn('w:eastAsia'), cn_font)


def set_paragraph_spacing(paragraph, before=0, after=0, line_spacing=1.15,
                          first_line_indent=None):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line_spacing
    if first_line_indent is not None:
        pf.first_line_indent = Pt(first_line_indent)


def add_section_heading(doc, text):
    """添加模块标题（带下划线分隔线）"""
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=10, after=4, line_spacing=1.2)
    run = p.add_run(text)
    set_run_font(run, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)

    # 下划线分隔
    p2 = doc.add_paragraph()
    set_paragraph_spacing(p2, before=0, after=4)
    run2 = p2.add_run('─' * 50)
    set_run_font(run2, size=SIZES['小五'], color=(180, 180, 180))


def add_experience_item(doc, company, title, period, bullets):
    """添加一段经历（公司/项目 + 职位 + 时间 + 要点）"""
    # 公司/项目 + 职位 + 时间 行
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=4, after=2, line_spacing=1.2)

    # 左侧：公司名
    run_company = p.add_run(company)
    set_run_font(run_company, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)

    # 职位
    if title:
        run_sep = p.add_run(' - ')
        set_run_font(run_sep, size=SIZES['小四'])
        run_title = p.add_run(title)
        set_run_font(run_title, size=SIZES['小四'])

    # 右侧时间（用 tab 或空格模拟右对齐）
    run_space = p.add_run('  ' * 8)
    set_run_font(run_space, size=SIZES['小四'])
    run_period = p.add_run(period)
    set_run_font(run_period, size=SIZES['小四'], color=(100, 100, 100))

    # 要点列表
    for bullet in bullets:
        bp = doc.add_paragraph()
        set_paragraph_spacing(bp, before=1, after=1, line_spacing=1.15)
        bp.paragraph_format.left_indent = Cm(0.8)
        run_bullet = bp.add_run('- ')
        set_run_font(run_bullet, size=SIZES['小四'], color=(100, 100, 100))
        run_text = bp.add_run(bullet)
        set_run_font(run_text, size=SIZES['小四'])


def add_skill_line(doc, category, items):
    """添加一行技能"""
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=2, after=2, line_spacing=1.2)
    run_cat = p.add_run(f'{category}：')
    set_run_font(run_cat, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)
    run_items = p.add_run(items)
    set_run_font(run_items, size=SIZES['小四'])


def add_simple_text(doc, text, size=SIZES['小四'], bold=False, align=None,
                    color=None, before=0, after=0):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    set_paragraph_spacing(p, before=before, after=after, line_spacing=1.2)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, color=color)
    return p


def setup_page(doc, top=1.5, bottom=1.5, left=2.0, right=2.0):
    section = doc.sections[0]
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


# ============================================================
# 简历生成
# ============================================================

def generate_resume(config, output_path):
    doc = Document()
    setup_page(doc)

    # --- 姓名和联系方式 ---
    name = config.get('name', '姓名')
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(p, before=0, after=4, line_spacing=1.3)
    run = p.add_run(name)
    set_run_font(run, cn_font=FONT_HEI, size=SIZES['二号'], bold=True)

    # 联系方式
    contact_parts = []
    if 'phone' in config:
        contact_parts.append(config['phone'])
    if 'email' in config:
        contact_parts.append(config['email'])
    if 'wechat' in config:
        contact_parts.append(f'微信：{config["wechat"]}')
    if 'github' in config:
        contact_parts.append(config['github'])

    if contact_parts:
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_paragraph_spacing(p2, before=0, after=8, line_spacing=1.2)
        run2 = p2.add_run(' | '.join(contact_parts))
        set_run_font(run2, size=SIZES['小四'], color=(80, 80, 80))

    # --- 各模块 ---
    for section in config.get('sections', []):
        sec_type = section.get('type', 'text')
        title = section.get('title', '')

        if title:
            add_section_heading(doc, title)

        if sec_type == 'education':
            for edu in section.get('items', []):
                p = doc.add_paragraph()
                set_paragraph_spacing(p, before=3, after=2, line_spacing=1.2)

                run_school = p.add_run(edu['school'])
                set_run_font(run_school, cn_font=FONT_HEI, size=SIZES['小四'], bold=True)

                run_sep = p.add_run('  ')
                set_run_font(run_sep, size=SIZES['小四'])

                run_major = p.add_run(edu.get('major', ''))
                set_run_font(run_major, size=SIZES['小四'])

                run_space = p.add_run('  ' * 8)
                set_run_font(run_space, size=SIZES['小四'])

                run_period = p.add_run(edu.get('period', ''))
                set_run_font(run_period, size=SIZES['小四'], color=(100, 100, 100))

                # 附加信息（GPA、排名、课程等）
                if 'details' in edu:
                    dp = doc.add_paragraph()
                    set_paragraph_spacing(dp, before=1, after=2, line_spacing=1.15)
                    run_det = dp.add_run(edu['details'])
                    set_run_font(run_det, size=SIZES['小四'], color=(60, 60, 60))

        elif sec_type == 'experience':
            for exp in section.get('items', []):
                add_experience_item(doc, exp['company'], exp.get('title', ''),
                                    exp.get('period', ''), exp.get('bullets', []))

        elif sec_type == 'skills':
            for skill in section.get('items', []):
                add_skill_line(doc, skill['category'], skill['content'])

        elif sec_type == 'awards':
            for award in section.get('items', []):
                p = doc.add_paragraph()
                set_paragraph_spacing(p, before=1, after=1, line_spacing=1.15)
                run_a = p.add_run(f'- {award}')
                set_run_font(run_a, size=SIZES['小四'])

        elif sec_type == 'text':
            for para in section.get('paragraphs', []):
                add_simple_text(doc, para, before=2, after=2)

    # 保存
    doc.save(output_path)
    print(f'简历已生成：{output_path}')
    return output_path


# ============================================================
# 命令行入口
# ============================================================

def main():
    parser = argparse.ArgumentParser(description='简历 Word 文档生成器')
    parser.add_argument('--config', '-c', type=str, help='JSON 配置文件路径')
    parser.add_argument('--output', '-o', type=str, default='简历.docx', help='输出文件路径')
    args = parser.parse_args()

    if args.config:
        with open(args.config, 'r', encoding='utf-8') as f:
            config = json.load(f)
        generate_resume(config, args.output)
    else:
        print('用法：python generate_resume.py --config resume.json --output 简历.docx')
        print('配置文件格式参考：resume_example.json')


if __name__ == '__main__':
    main()

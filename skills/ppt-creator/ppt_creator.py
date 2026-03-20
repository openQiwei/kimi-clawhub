#!/usr/bin/env python3
"""
PPT 创建与美化工具
提供专业的PPT生成和排版功能
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn, nsmap
from pptx.oxml import parse_xml
import os

# ==================== 模板配置 ====================

TEMPLATES = {
    "business": {
        "name": "商务蓝",
        "theme_color": RGBColor(31, 73, 125),      # 深蓝
        "accent_color": RGBColor(68, 114, 196),    # 浅蓝
        "bg_color": RGBColor(255, 255, 255),       # 白色
        "text_color": RGBColor(64, 64, 64),        # 深灰
        "title_font": "微软雅黑",
        "body_font": "微软雅黑",
        "desc": "适用于商务汇报、数据分析"
    },
    "creative": {
        "name": "创意红",
        "theme_color": RGBColor(192, 0, 0),        # 红色
        "accent_color": RGBColor(255, 102, 102),   # 浅红
        "bg_color": RGBColor(255, 255, 255),
        "text_color": RGBColor(64, 64, 64),
        "title_font": "Arial",
        "body_font": "Arial",
        "desc": "适用于产品发布、创意提案"
    },
    "minimalist": {
        "name": "简约灰",
        "theme_color": RGBColor(68, 84, 106),      # 灰色
        "accent_color": RGBColor(128, 128, 128),   # 中灰
        "bg_color": RGBColor(250, 250, 250),       # 浅灰背景
        "text_color": RGBColor(51, 51, 51),
        "title_font": "Helvetica",
        "body_font": "Helvetica",
        "desc": "适用于学术报告、技术分享"
    },
    "vibrant": {
        "name": "活力橙",
        "theme_color": RGBColor(255, 127, 39),     # 橙色
        "accent_color": RGBColor(255, 192, 0),     # 黄色
        "bg_color": RGBColor(255, 255, 255),
        "text_color": RGBColor(64, 64, 64),
        "title_font": "微软雅黑",
        "body_font": "微软雅黑",
        "desc": "适用于教育培训、活动宣传"
    }
}

# ==================== 样式常量 ====================

class Style:
    """样式常量"""
    # 字体大小
    TITLE_SIZE = Pt(44)
    SUBTITLE_SIZE = Pt(28)
    HEADING_SIZE = Pt(36)
    BODY_SIZE = Pt(24)
    CAPTION_SIZE = Pt(18)
    FOOTNOTE_SIZE = Pt(14)
    
    # 间距
    MARGIN = Inches(0.5)
    PARAGRAPH_SPACING = Pt(12)
    
    # 颜色
    WHITE = RGBColor(255, 255, 255)
    BLACK = RGBColor(0, 0, 0)
    GRAY = RGBColor(128, 128, 128)
    LIGHT_GRAY = RGBColor(200, 200, 200)

# ==================== PPT创建器 ====================

class PPTCreator:
    """PPT创建与美化工具类"""
    
    def __init__(self, template="business"):
        """
        初始化PPT创建器
        
        Args:
            template: 模板名称 (business/creative/minimalist/vibrant)
        """
        self.prs = Presentation()
        self.template = TEMPLATES.get(template, TEMPLATES["business"])
        self.theme_color = self.template["theme_color"]
        self.accent_color = self.template["accent_color"]
        self.text_color = self.template["text_color"]
        
    def add_title_slide(self, title, subtitle=""):
        """
        添加标题幻灯片（美化版）
        
        Args:
            title: 主标题
            subtitle: 副标题
        """
        slide_layout = self.prs.slide_layouts[6]  # 空白布局
        slide = self.prs.slides.add_slide(slide_layout)
        
        # 添加装饰线条
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(3.5),
            Inches(10), Inches(0.05)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = self.theme_color
        line.line.fill.background()
        
        # 添加主标题
        title_box = slide.shapes.add_textbox(
            Inches(1), Inches(2.5), Inches(8), Inches(1)
        )
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Style.TITLE_SIZE
        p.font.bold = True
        p.font.color.rgb = self.theme_color
        p.font.name = self.template["title_font"]
        
        # 添加副标题
        if subtitle:
            sub_box = slide.shapes.add_textbox(
                Inches(1), Inches(3.7), Inches(8), Inches(0.8)
            )
            tf = sub_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = subtitle
            p.alignment = PP_ALIGN.CENTER
            p.font.size = Style.SUBTITLE_SIZE
            p.font.color.rgb = self.text_color
            p.font.name = self.template["body_font"]
        
        return slide
    
    def add_content_slide(self, title, content_list, subtitle=""):
        """
        添加内容幻灯片（带项目符号美化）
        
        Args:
            title: 页面标题
            content_list: 内容列表（字符串列表或字典列表）
            subtitle: 副标题（可选）
        """
        slide_layout = self.prs.slide_layouts[6]  # 空白布局
        slide = self.prs.slides.add_slide(slide_layout)
        
        # 顶部装饰条
        header_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(10), Inches(0.15)
        )
        header_bar.fill.solid()
        header_bar.fill.fore_color.rgb = self.theme_color
        header_bar.line.fill.background()
        
        # 页面标题
        title_box = slide.shapes.add_textbox(
            Inches(0.8), Inches(0.4), Inches(8.4), Inches(0.8)
        )
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Style.HEADING_SIZE
        p.font.bold = True
        p.font.color.rgb = self.theme_color
        p.font.name = self.template["title_font"]
        
        # 副标题
        y_pos = 1.3
        if subtitle:
            sub_box = slide.shapes.add_textbox(
                Inches(0.8), Inches(y_pos), Inches(8.4), Inches(0.5)
            )
            tf = sub_box.text_frame
            p = tf.paragraphs[0]
            p.text = subtitle
            p.font.size = Style.CAPTION_SIZE
            p.font.color.rgb = self.text_color
            p.font.name = self.template["body_font"]
            y_pos = 1.9
        
        # 内容区域
        content_box = slide.shapes.add_textbox(
            Inches(0.8), Inches(y_pos), Inches(8.4), Inches(5)
        )
        tf = content_box.text_frame
        tf.word_wrap = True
        
        # 填充内容
        for i, item in enumerate(content_list):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            
            if isinstance(item, dict):
                p.text = item.get("text", "")
                p.level = item.get("level", 0)
                font_color = item.get("color", self.text_color)
                bold = item.get("bold", False)
            else:
                p.text = f"● {item}"  # 添加项目符号
                p.level = 0
                font_color = self.text_color
                bold = False
            
            p.font.size = Style.BODY_SIZE
            p.font.color.rgb = font_color
            p.font.name = self.template["body_font"]
            p.font.bold = bold
            p.space_after = Style.PARAGRAPH_SPACING
        
        return slide
    
    def add_table_slide(self, title, headers, rows, col_widths=None):
        """
        添加表格幻灯片（美化版）
        
        Args:
            title: 页面标题
            headers: 表头列表
            rows: 数据行（二维列表）
            col_widths: 列宽列表（可选）
        """
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        
        # 顶部装饰条
        header_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(10), Inches(0.15)
        )
        header_bar.fill.solid()
        header_bar.fill.fore_color.rgb = self.theme_color
        header_bar.line.fill.background()
        
        # 页面标题
        title_box = slide.shapes.add_textbox(
            Inches(0.8), Inches(0.4), Inches(8.4), Inches(0.8)
        )
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Style.HEADING_SIZE
        p.font.bold = True
        p.font.color.rgb = self.theme_color
        
        # 创建表格
        num_rows = len(rows) + 1
        num_cols = len(headers)
        
        table = slide.shapes.add_table(
            num_rows, num_cols,
            Inches(0.8), Inches(1.4),
            Inches(8.4), Inches(0.6 * num_rows)
        ).table
        
        # 设置列宽
        if col_widths:
            for i, width in enumerate(col_widths):
                if i < num_cols:
                    table.columns[i].width = Inches(width)
        
        # 填充表头
        for i, header in enumerate(headers):
            cell = table.cell(0, i)
            cell.text = header
            cell.fill.solid()
            cell.fill.fore_color.rgb = self.theme_color
            
            for paragraph in cell.text_frame.paragraphs:
                paragraph.alignment = PP_ALIGN.CENTER
                for run in paragraph.runs:
                    run.font.bold = True
                    run.font.color.rgb = Style.WHITE
                    run.font.size = Style.BODY_SIZE
        
        # 填充数据
        for row_idx, row_data in enumerate(rows, start=1):
            for col_idx, cell_text in enumerate(row_data):
                if col_idx < num_cols:
                    cell = table.cell(row_idx, col_idx)
                    cell.text = str(cell_text)
                    
                    # 隔行变色
                    if row_idx % 2 == 0:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = RGBColor(245, 245, 245)
                    
                    for paragraph in cell.text_frame.paragraphs:
                        paragraph.alignment = PP_ALIGN.CENTER
                        for run in paragraph.runs:
                            run.font.color.rgb = self.text_color
                            run.font.size = Style.CAPTION_SIZE
        
        return slide
    
    def add_section_divider(self, section_title, section_number=""):
        """
        添加章节分隔页
        
        Args:
            section_title: 章节标题
            section_number: 章节编号（可选）
        """
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        
        # 背景色块
        bg_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(10), Inches(7.5)
        )
        bg_shape.fill.solid()
        bg_shape.fill.fore_color.rgb = self.theme_color
        bg_shape.line.fill.background()
        
        # 章节编号
        if section_number:
            num_box = slide.shapes.add_textbox(
                Inches(1), Inches(2.5), Inches(8), Inches(1)
            )
            tf = num_box.text_frame
            p = tf.paragraphs[0]
            p.text = section_number
            p.alignment = PP_ALIGN.CENTER
            p.font.size = Pt(72)
            p.font.bold = True
            p.font.color.rgb = self.accent_color
        
        # 章节标题
        title_box = slide.shapes.add_textbox(
            Inches(1), Inches(3.5), Inches(8), Inches(1)
        )
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = section_title
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Style.HEADING_SIZE
        p.font.bold = True
        p.font.color.rgb = Style.WHITE
        
        return slide
    
    def save(self, filepath):
        """保存PPT文件"""
        self.prs.save(filepath)
        return filepath


# ==================== 便捷函数 ====================

def create_ppt_from_outline(outline_data, template="business", output_path=None):
    """
    从大纲数据生成PPT
    
    Args:
        outline_data: 大纲数据字典
        template: 模板名称
        output_path: 输出路径
    
    Returns:
        生成的文件路径
    """
    creator = PPTCreator(template=template)
    
    # 添加标题页
    creator.add_title_slide(
        outline_data.get("title", "演示文稿"),
        outline_data.get("subtitle", "")
    )
    
    # 添加内容页
    for page in outline_data.get("pages", []):
        page_type = page.get("type", "content")
        
        if page_type == "content":
            creator.add_content_slide(
                page.get("title", ""),
                page.get("content", []),
                page.get("subtitle", "")
            )
        elif page_type == "table":
            creator.add_table_slide(
                page.get("title", ""),
                page.get("headers", []),
                page.get("rows", [])
            )
        elif page_type == "section":
            creator.add_section_divider(
                page.get("title", ""),
                page.get("number", "")
            )
    
    # 保存
    if not output_path:
        output_path = "/root/.openclaw/workspace/output.pptx"
    
    creator.save(output_path)
    return output_path


def quick_create_ppt(title, pages, template="business", output_path=None):
    """
    快速创建PPT
    
    Args:
        title: 主标题
        pages: 页面列表，每个页面是一个字典
        template: 模板名称
        output_path: 输出路径
    """
    outline = {
        "title": title,
        "subtitle": "",
        "pages": pages
    }
    return create_ppt_from_outline(outline, template, output_path)


# ==================== 示例用法 ====================

if __name__ == "__main__":
    # 示例：创建产品提案PPT
    outline = {
        "title": "小猪佩奇IP联名山楂棒",
        "subtitle": "零食产品开发方案",
        "pages": [
            {
                "type": "section",
                "title": "市场分析",
                "number": "01"
            },
            {
                "type": "content",
                "title": "市场趋势",
                "content": [
                    "山楂零食市场规模持续增长",
                    "IP联名产品溢价能力强",
                    "儿童健康零食需求旺盛"
                ]
            },
            {
                "type": "table",
                "title": "竞品对比",
                "headers": ["产品", "价格", "规格", "特点"],
                "rows": [
                    ["山楂棒棒糖", "¥15", "50g", "独立包装"],
                    ["山楂卷", "¥12", "100g", "家庭装"],
                    ["山楂片", "¥8", "80g", "传统口味"]
                ]
            }
        ]
    }
    
    output = create_ppt_from_outline(outline, template="vibrant")
    print(f"PPT已生成：{output}")

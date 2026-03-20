from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# 创建演示文稿
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ===== 第1页：封面 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

# 标题
title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.333), Inches(1.5))
tf = title_box.text_frame
tf.text = "小猪佩奇IP联名山楂棒产品提案"
p = tf.paragraphs[0]
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 105, 180)
p.alignment = PP_ALIGN.CENTER

# 副标题
sub_box = slide.shapes.add_textbox(Inches(1), Inches(4.2), Inches(11.333), Inches(1))
tf2 = sub_box.text_frame
tf2.text = "10款创新产品开发方案 | 对标奥赛战略"
p2 = tf2.paragraphs[0]
p2.font.size = Pt(24)
p2.font.color.rgb = RGBColor(100, 100, 100)
p2.alignment = PP_ALIGN.CENTER

# 日期
date_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(11.333), Inches(0.5))
tf3 = date_box.text_frame
tf3.text = "2026年3月"
p3 = tf3.paragraphs[0]
p3.font.size = Pt(18)
p3.font.color.rgb = RGBColor(150, 150, 150)
p3.alignment = PP_ALIGN.CENTER

# ===== 第2页：市场洞察 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
tf = title.text_frame
tf.text = "01 市场洞察与机会"
p = tf.paragraphs[0]
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 105, 180)

content = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.5), Inches(5))
tf = content.text_frame
tf.text = "• 山楂零食市场规模超百亿，年增长率12%\n\n• 儿童零食赛道：家长关注配料简单(71.8%)、营养价值(67.3%)\n\n• IP联名趋势：小黄人×奥赛验证成功\n\n• 小猪佩奇优势：全球知名IP，粉红色主调+温馨家庭场景，教育属性强"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(20)
    paragraph.font.color.rgb = RGBColor(60, 60, 60)

# ===== 第3页：产品矩阵总览 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
tf = title.text_frame
tf.text = "02 产品矩阵总览"
p = tf.paragraphs[0]
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 105, 180)

# 创建表格
rows, cols = 6, 3
left = Inches(0.8)
top = Inches(1.8)
width = Inches(11.5)
height = Inches(5)

table = slide.shapes.add_table(rows, cols, left, top, width, height).table

headers = ["产品线", "代表产品", "价格带"]
for i, header in enumerate(headers):
    cell = table.cell(0, i)
    cell.text = header
    cell.text_frame.paragraphs[0].font.bold = True
    cell.text_frame.paragraphs[0].font.size = Pt(16)

data = [
    ["经典IP线", "佩奇经典山楂棒、乔治恐龙山楂棒", "¥29.9-32.9"],
    ["家庭分享线", "佩奇一家分享装", "¥49.9"],
    ["创新口感线", "爆浆泥坑山楂球、软糖双层棒", "¥19.9-34.9"],
    ["健康功能线", "益生元彩虹条、低糖气球棒", "¥35.9-39.9"],
    ["教育认知线", "数字认知山楂片", "¥26.9"]
]

for i, row_data in enumerate(data, 1):
    for j, text in enumerate(row_data):
        table.cell(i, j).text = text
        table.cell(i, j).text_frame.paragraphs[0].font.size = Pt(14)

# ===== 第4-11页：详细产品介绍 =====
products = [
    ("03 经典IP线 | 佩奇经典山楂棒", "• 产品形态：佩奇头像造型棒棒糖\n• 规格：18g×30支/盒\n• 价格：¥29.9\n• 卖点：佩奇经典头像+粉红色包装\n• 目标人群：3-8岁女童"),
    ("04 经典IP线 | 乔治恐龙山楂棒", "• 产品形态：乔治+恐龙双造型组合\n• 规格：15g×36支/盒\n• 价格：¥32.9\n• 卖点：恐龙先生联名，添加DHA\n• 目标人群：3-8岁男童"),
    ("05 家庭分享线 | 佩奇一家分享装", "• 产品形态：佩奇、乔治、猪爸爸、猪妈妈四款\n• 规格：20g×24支/礼盒\n• 价格：¥49.9\n• 卖点：家庭情感联结，附赠贴纸\n• 目标人群：多孩家庭"),
    ("06 创新口感线 | 爆浆泥坑山楂球", "• 产品形态：泥坑造型夹心山楂球\n• 规格：12g×20颗/袋\n• 价格：¥19.9\n• 卖点：跳泥坑场景还原，爆浆口感\n• 目标人群：5-12岁儿童"),
    ("07 健康功能线 | 益生元彩虹山楂条", "• 产品形态：彩虹七色山楂条\n• 规格：10g×28条/罐\n• 价格：¥35.9\n• 卖点：天然果蔬调色，益生元护肠道\n• 目标人群：2-6岁学龄前"),
    ("08 教育认知线 | 数字认知山楂片", "• 产品形态：0-9数字造型山楂片\n• 规格：15g×30片/盒\n• 价格：¥26.9\n• 卖点：早教概念，附数字卡片\n• 目标人群：2-5岁早教阶段"),
    ("09 礼品线 | 佩奇的糖果屋礼盒", "• 产品形态：佩奇房子造型礼盒\n• 规格：350g组合装\n• 价格：¥68\n• 卖点：高溢价礼盒，精致造型\n• 目标人群：礼品市场"),
    ("10 健康功能线 | 低糖气球山楂棒", "• 产品形态：气球造型山楂棒\n• 规格：12g×40支/量贩装\n• 价格：¥39.9\n• 卖点：0蔗糖，安全纸棒\n• 目标人群：控糖家庭"),
]

for title_text, content_text in products:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
    tf = title.text_frame
    tf.text = title_text
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 105, 180)
    
    content = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.5), Inches(5))
    tf = content.text_frame
    tf.text = content_text
    for paragraph in tf.paragraphs:
        paragraph.font.size = Pt(22)
        paragraph.font.color.rgb = RGBColor(60, 60, 60)

# ===== 第12页：定价策略 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
tf = title.text_frame
tf.text = "11 定价策略与毛利率"
p = tf.paragraphs[0]
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 105, 180)

rows, cols = 4, 3
left = Inches(1.5)
top = Inches(2)
width = Inches(10)
height = Inches(4.5)

table = slide.shapes.add_table(rows, cols, left, top, width, height).table

headers = ["产品梯队", "价格区间", "预期毛利率"]
for i, header in enumerate(headers):
    cell = table.cell(0, i)
    cell.text = header
    cell.text_frame.paragraphs[0].font.bold = True
    cell.text_frame.paragraphs[0].font.size = Pt(18)

data = [
    ["走量款", "¥19.9-29.9", "15-20%"],
    ["利润款", "¥32.9-39.9", "25-35%"],
    ["礼品款", "¥49.9-68", "30-40%"]
]

for i, row_data in enumerate(data, 1):
    for j, text in enumerate(row_data):
        table.cell(i, j).text = text
        table.cell(i, j).text_frame.paragraphs[0].font.size = Pt(16)

# ===== 第13页：总结 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
tf = title.text_frame
tf.text = "12 核心总结"
p = tf.paragraphs[0]
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 105, 180)

content = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.5), Inches(5))
tf = content.text_frame
tf.text = "• 差异化定位：相比奥赛小黄人搞怪酷感，小猪佩奇主打温馨家庭+早期教育\n\n• 核心卖点：IP视觉化+情感场景+健康升级\n\n• 价格带覆盖：¥19.9-68，从走量款到高端礼盒全覆盖\n\n• 目标：切入2-6岁低龄段市场，打造寓教于乐第一品牌"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(20)
    paragraph.font.color.rgb = RGBColor(60, 60, 60)

# 保存
output_path = "/root/.openclaw/workspace/小猪佩奇山楂棒产品提案.pptx"
prs.save(output_path)
print(f"PPT已生成: {output_path}")
print(f"共 {len(prs.slides)} 页")

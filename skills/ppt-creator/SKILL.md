# PPT Creator & Beautifier Skill

PPT 创建与美化技能 - 生成高质量、排版精美的 PowerPoint 演示文稿。

## 功能

1. **创建PPT** - 从零生成结构化演示文稿
2. **美化排版** - 自动优化字体、颜色、布局
3. **应用模板** - 使用预设模板快速生成专业PPT
4. **数据可视化** - 插入表格、图表
5. **读取PPT** - 解析现有PPT内容

## 模板库

### 商务蓝模板 (business)
- 主题色：深蓝 RGB(31, 73, 125)
- 字体：微软雅黑
- 适用：商务汇报、数据分析

### 创意红模板 (creative)
- 主题色：红色 RGB(192, 0, 0)
- 字体：Arial
- 适用：产品发布、创意提案

### 简约灰模板 (minimalist)
- 主题色：灰色 RGB(68, 84, 106)
- 字体：Helvetica
- 适用：学术报告、技术分享

### 活力橙模板 (vibrant)
- 主题色：橙色 RGB(255, 127, 39)
- 字体：微软雅黑
- 适用：教育培训、活动宣传

## 使用方式

### 1. 直接生成PPT

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# 创建演示文稿
prs = Presentation()

# 选择模板风格（商务蓝）
THEME_COLOR = RGBColor(31, 73, 125)  # 商务蓝
TITLE_FONT_SIZE = Pt(44)
BODY_FONT_SIZE = Pt(24)

# 添加标题页
slide_layout = prs.slide_layouts[0]  # 标题幻灯片
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "产品提案报告"
subtitle.text = "小猪佩奇IP联名山楂棒零食开发方案"

# 设置标题样式
for run in title.text_frame.paragraphs[0].runs:
    run.font.size = TITLE_FONT_SIZE
    run.font.bold = True
    run.font.color.rgb = THEME_COLOR

# 保存
prs.save('/root/.openclaw/workspace/output.pptx')
```

### 2. 使用美化函数

```python
# 添加带样式的内容页
slide_layout = prs.slide_layouts[1]  # 标题和内容
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
content = slide.placeholders[1]

title.text = "市场分析"

# 添加带项目符号的内容
tf = content.text_frame
tf.text = "市场规模持续增长"

p = tf.add_paragraph()
p.text = "预计2026年突破100亿"
p.level = 1  # 二级缩进

p = tf.add_paragraph()
p.text = "消费者偏好健康零食"
p.level = 1
```

### 3. 插入表格（产品对比）

```python
# 添加表格页
slide_layout = prs.slide_layouts[5]  # 仅标题
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "产品对比"

# 创建表格
rows, cols = 4, 4
left = Inches(1)
top = Inches(1.5)
width = Inches(8)
height = Inches(4)

table = slide.shapes.add_table(rows, cols, left, top, width, height).table

# 表头
table.cell(0, 0).text = "产品名称"
table.cell(0, 1).text = "价格"
table.cell(0, 2).text = "规格"
table.cell(0, 3).text = "特点"

# 填充数据
table.cell(1, 0).text = "山楂棒棒糖"
table.cell(1, 1).text = "¥15"
table.cell(1, 2).text = "50g"
table.cell(1, 3).text = "独立包装"

# 设置表头背景色
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

for col in range(cols):
    cell = table.cell(0, col)
    cell.fill.solid()
    cell.fill.fore_color.rgb = THEME_COLOR
    # 文字白色
    for paragraph in cell.text_frame.paragraphs:
        for run in paragraph.runs:
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.bold = True
```

## 最佳实践

1. **内容结构化**：先规划大纲，再生成PPT
2. **一页一主题**：每页幻灯片聚焦一个核心观点
3. **表格化对比**：产品对比、数据分析使用表格
4. **字体大小**：
   - 标题：36-44pt
   - 副标题：24-32pt
   - 正文：18-24pt
   - 注释：12-14pt
5. **配色原则**：
   - 主色：主题色（占60%）
   - 辅色：灰色/白色（占30%）
   - 强调色：亮色（占10%）
6. **留白**：四周留1英寸边距，内容不要太满

## 依赖

```bash
pip install python-pptx
```

## 文件位置

`/root/.openclaw/workspace/skills/ppt-creator/`

## 作者

Kimi Claw - 持续学习PPT美化技能

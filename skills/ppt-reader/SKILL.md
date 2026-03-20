# PPT Reader Skill

读取并提取 PowerPoint (.pptx) 文件的内容。

## 安装

```bash
pip install python-pptx
```

## 使用

当用户要求读取、分析或提取PPT文件内容时，使用此技能。

### 示例用法

```python
from pptx import Presentation

# 加载PPT文件
prs = Presentation('/path/to/file.pptx')

# 遍历所有幻灯片
for slide_num, slide in enumerate(prs.slides, 1):
    print(f"=== 幻灯片 {slide_num} ===")
    
    # 遍历幻灯片中的所有形状
    for shape in slide.shapes:
        # 提取文本框内容
        if shape.has_text_frame:
            for paragraph in shape.text_frame.paragraphs:
                text = ''.join(run.text for run in paragraph.runs)
                if text.strip():
                    print(text)
        
        # 提取表格数据
        if shape.has_table:
            table = shape.table
            for row in table.rows:
                row_data = [cell.text_frame.text for cell in row.cells]
                print(f"表格行: {row_data}")
```

## 输出格式

提取的内容按幻灯片组织，包含：
- 幻灯片编号
- 所有文本内容（按段落）
- 表格数据（如有）
- 图片占位符（图片本身需单独处理）

## 限制

- 仅支持 .pptx 格式（Office 2007+）
- 不支持 .ppt 旧格式
- 图片提取需额外处理
- 复杂动画和过渡效果无法读取

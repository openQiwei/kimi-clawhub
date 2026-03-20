from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# 创建演示文稿 - 参考宝可梦软糖提案风格
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# 产品数据（按参考PPT格式）
products = [
    {
        "title": "佩奇经典山楂棒",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "原味",
        "spec": "18g/支×30支/盒×12盒/箱",
        "selling_points": "①佩奇头像造型 ②无添加香精色素 ③安全纸棒设计",
        "form": "佩奇头像造型棒棒糖+粉红色独立包装",
        "ingredients": "山楂、白砂糖、水、天然果蔬粉",
        "channel": "商超、便利店、电商平台",
        "factory_price": "28元/盒",
        "retail_price": "29.9元/盒"
    },
    {
        "title": "乔治恐龙山楂棒",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "蓝莓味",
        "spec": "15g/支×36支/盒×10盒/箱",
        "selling_points": "①乔治+恐龙双造型 ②添加DHA藻油 ③独立包装",
        "form": "乔治+恐龙双造型组合+蓝绿色包装",
        "ingredients": "山楂、白砂糖、蓝莓汁、DHA藻油",
        "channel": "商超、母婴店、电商平台",
        "factory_price": "30元/盒",
        "retail_price": "32.9元/盒"
    },
    {
        "title": "佩奇一家分享装",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "原味、蓝莓味、草莓味",
        "spec": "20g/支×24支/礼盒×8盒/箱",
        "selling_points": "①四款家庭造型 ②附赠佩奇贴纸 ③独立包装便于分享",
        "form": "佩奇、乔治、猪爸爸、猪妈妈四款造型礼盒",
        "ingredients": "山楂、白砂糖、天然果汁",
        "channel": "礼品渠道、商超、电商平台",
        "factory_price": "45元/盒",
        "retail_price": "49.9元/盒"
    },
    {
        "title": "爆浆泥坑山楂球",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "草莓爆浆味",
        "spec": "12g/颗×20颗/袋×20袋/箱",
        "selling_points": "①泥坑造型还原经典场景 ②爆浆夹心口感 ③独立包装",
        "form": "泥坑造型夹心山楂球+彩膜包装",
        "ingredients": "山楂、白砂糖、草莓果酱、琼脂",
        "channel": "商超、便利店、电商平台",
        "factory_price": "18元/袋",
        "retail_price": "19.9元/袋"
    },
    {
        "title": "益生元彩虹山楂条",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "混合果蔬味（彩虹七色）",
        "spec": "10g/条×28条/罐×12罐/箱",
        "selling_points": "①七种天然果蔬调色 ②添加益生元护肠道 ③颜色认知教育",
        "form": "彩虹七色山楂条+罐装",
        "ingredients": "山楂、低聚果糖（益生元）、天然果蔬粉",
        "channel": "母婴店、商超、电商平台",
        "factory_price": "32元/罐",
        "retail_price": "35.9元/罐"
    },
    {
        "title": "数字认知山楂片",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "原味",
        "spec": "15g/片×30片/盒×15盒/箱",
        "selling_points": "①0-9数字造型 ②附赠数字学习卡片 ③寓教于乐",
        "form": "0-9数字造型山楂片+盒装",
        "ingredients": "山楂、白砂糖、水",
        "channel": "母婴店、早教机构、电商平台",
        "factory_price": "24元/盒",
        "retail_price": "26.9元/盒"
    },
    {
        "title": "佩奇的糖果屋礼盒",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "原味、蓝莓味、草莓味",
        "spec": "350g/礼盒（含三款产品）×8盒/箱",
        "selling_points": "①佩奇房子造型礼盒 ②高溢价礼品装 ③多口味组合",
        "form": "佩奇房子造型礼盒+内含三款产品",
        "ingredients": "山楂、白砂糖、天然果汁",
        "channel": "礼品渠道、商超、电商平台",
        "factory_price": "58元/盒",
        "retail_price": "68元/盒"
    },
    {
        "title": "低糖气球山楂棒",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "原味（木糖醇代糖）",
        "spec": "12g/支×40支/盒×10盒/箱",
        "selling_points": "①0蔗糖配方护牙齿 ②气球造型 ③安全纸棒防戳伤",
        "form": "气球造型山楂棒+量贩装",
        "ingredients": "山楂、木糖醇、水、天然香精",
        "channel": "母婴店、商超、电商平台",
        "factory_price": "35元/盒",
        "retail_price": "39.9元/盒"
    },
    {
        "title": "软糖夹心山楂双层棒",
        "subtitle": "小猪佩奇IP联名款",
        "flavors": "草莓软糖夹心",
        "spec": "15g/支×24支/盒×12盒/箱",
        "selling_points": "①外层山楂+内层软糖双重口感 ②佩奇蝴蝶结造型 ③新奇体验",
        "form": "双层结构棒棒糖+蝴蝶结造型",
        "ingredients": "山楂、白砂糖、草莓软糖、琼脂",
        "channel": "商超、便利店、电商平台",
        "factory_price": "30元/盒",
        "retail_price": "34.9元/盒"
    },
    {
        "title": "春日野餐限定礼盒",
        "subtitle": "小猪佩奇IP联名款（季节限定）",
        "flavors": "原味、蓝莓味、草莓味",
        "spec": "450g/礼盒（含三款产品+野餐垫）×6盒/箱",
        "selling_points": "①季节限定稀缺性 ②附赠佩奇野餐垫 ③春日野餐场景",
        "form": "野餐篮造型礼盒+实用周边",
        "ingredients": "山楂、白砂糖、天然果汁",
        "channel": "礼品渠道、商超、电商平台",
        "factory_price": "75元/盒",
        "retail_price": "88元/盒"
    }
]

# ===== 第1页：封面 =====
slide = prs.slides.add_slide(prs.slide_layouts[6])

# 主标题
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

# ===== 第2页起：每页一个产品（参考宝可梦PPT格式） =====
for i, prod in enumerate(products, 1):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 产品标题（顶部大标题）
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    tf.text = f"{prod['title']}——{prod['subtitle']}"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 105, 180)
    
    # 副标题（风味说明）
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.1), Inches(12), Inches(0.5))
    tf = subtitle_box.text_frame
    tf.text = prod['flavors']
    p = tf.paragraphs[0]
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(100, 100, 100)
    
    # 三栏布局标题
    # 01 产品
    col1_title = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(3.5), Inches(0.5))
    tf = col1_title.text_frame
    tf.text = "01 产品"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 105, 180)
    
    # 02 渠道
    col2_title = slide.shapes.add_textbox(Inches(4.5), Inches(2), Inches(3.5), Inches(0.5))
    tf = col2_title.text_frame
    tf.text = "02 渠道"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 105, 180)
    
    # 03 价格
    col3_title = slide.shapes.add_textbox(Inches(8.5), Inches(2), Inches(3.5), Inches(0.5))
    tf = col3_title.text_frame
    tf.text = "03 价格"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 105, 180)
    
    # 产品栏内容
    col1_content = slide.shapes.add_textbox(Inches(0.5), Inches(2.6), Inches(3.5), Inches(4))
    tf = col1_content.text_frame
    tf.word_wrap = True
    content_text = f"l 产品名称：{prod['title']}\n"
    content_text += f"l 产品风味：{prod['flavors']}\n"
    content_text += f"l 产品规格：{prod['spec']}\n"
    content_text += f"l 产品卖点：{prod['selling_points']}\n"
    content_text += f"l 产品形态：{prod['form']}\n"
    content_text += f"l 配料：{prod['ingredients']}"
    tf.text = content_text
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(60, 60, 60)
    
    # 渠道栏内容
    col2_content = slide.shapes.add_textbox(Inches(4.5), Inches(2.6), Inches(3.5), Inches(4))
    tf = col2_content.text_frame
    tf.word_wrap = True
    channel_text = f"l 销售渠道：{prod['channel']}"
    tf.text = channel_text
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(60, 60, 60)
    
    # 价格栏内容
    col3_content = slide.shapes.add_textbox(Inches(8.5), Inches(2.6), Inches(3.5), Inches(4))
    tf = col3_content.text_frame
    tf.word_wrap = True
    price_text = f"l 预估出厂价：{prod['factory_price']}\n"
    price_text += f"l 建议零售价：{prod['retail_price']}"
    tf.text = price_text
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(60, 60, 60)

# 保存
output_path = "/root/.openclaw/workspace/小猪佩奇山楂棒产品提案.pptx"
prs.save(output_path)
print(f"PPT已生成: {output_path}")
print(f"共 {len(prs.slides)} 页（1页封面 + {len(products)}页产品）")

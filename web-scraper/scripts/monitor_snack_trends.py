#!/usr/bin/env python3
"""
零食话题监控主脚本 (Playwright增强版)
整合小红书和微博数据，使用浏览器自动化抓取
"""

import subprocess
import json
import re
from datetime import datetime
from pathlib import Path

# 监控的关键词列表
SNACK_KEYWORDS = [
    # 山楂类
    '山楂', '山楂片', '山楂糕', '山楂条', '糖葫芦', '山楂干', '山楂球',
    # 膨化类
    '薯片', '虾条', '爆米花', '玉米片', '薯条', '虾片', '饼干', '威化',
    '膨化', '膨化食品', '零食', '追剧零食', '办公室零食',
    # 品牌相关
    '乐事', '旺旺', '好丽友', '卫龙', '三只松鼠', '良品铺子'
]

def run_script(script_path, args=None):
    """运行抓取脚本"""
    try:
        cmd = ['python3', str(script_path)]
        if args:
            cmd.extend(args)
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"Script error: {result.stderr}")
            return None
    except Exception as e:
        print(f"Error running script: {e}")
        return None

def filter_snack_topics(topics):
    """筛选与零食相关的话题"""
    filtered = []
    for topic in topics:
        keyword = topic.get('keyword', '')
        # 过滤掉无效内容
        if len(keyword) > 50 or '全部' in keyword or '图文' in keyword or '筛选' in keyword:
            continue
        if any(kw in keyword for kw in SNACK_KEYWORDS):
            filtered.append(topic)
    return filtered

def save_results(data, output_dir='./monitoring_results'):
    """保存结果到文件"""
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    date_str = datetime.now().strftime('%Y-%m-%d')
    filename = f"snack_trends_{date_str}.json"
    filepath = output_path / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    return filepath

def generate_report(data):
    """生成可读性报告"""
    lines = []
    lines.append("=" * 60)
    lines.append("🍿 零食热门话题监控报告")
    lines.append(f"📅 抓取时间: {data['fetch_time']}")
    lines.append("=" * 60)
    
    # 小红书数据
    if 'xiaohongshu' in data:
        lines.append("\n📕 小红书热门话题:")
        xhs_topics = data['xiaohongshu'].get('hot_topics', [])
        xhs_snack = filter_snack_topics(xhs_topics)
        if xhs_snack:
            for t in xhs_snack[:10]:
                lines.append(f"  [{t.get('rank', '-')}] {t.get('keyword', '')} (热度: {t.get('hot_score', 0)})")
        else:
            lines.append("  暂无零食相关热门话题")
        
        # 显示关键词搜索摘要
        keyword_search = data['xiaohongshu'].get('keyword_search', [])
        if keyword_search:
            lines.append(f"\n  关键词搜索完成: {len(keyword_search)} 个关键词")
            for ks in keyword_search[:3]:
                lines.append(f"    - {ks['keyword']}: {len(ks.get('sample_notes', []))} 条笔记")
    
    # 微博数据
    if 'weibo' in data:
        lines.append("\n📱 微博热门话题:")
        wb_topics = data['weibo'].get('hot_topics', [])
        wb_snack = filter_snack_topics(wb_topics)
        if wb_snack:
            for t in wb_snack[:10]:
                label = t.get('label', '')
                lines.append(f"  [{t.get('rank', '-')}] {t.get('keyword', '')} {label} (热度: {t.get('hot_score', 0)})")
        else:
            lines.append("  暂无零食相关热门话题")
    
    lines.append("\n" + "=" * 60)
    return "\n".join(lines)

def main():
    """主函数"""
    print("🚀 开始抓取零食话题数据...")
    
    script_dir = Path(__file__).parent
    
    # 抓取数据 (使用 Playwright 版本的小红书抓取)
    print("📕 正在抓取小红书数据 (Playwright)...")
    xhs_data = run_script(script_dir / 'fetch_xiaohongshu_playwright.py', SNACK_KEYWORDS)
    
    print("📱 正在抓取微博数据...")
    weibo_data = run_script(script_dir / 'fetch_weibo.py', SNACK_KEYWORDS)
    
    # 整合结果
    results = {
        'fetch_time': datetime.now().isoformat(),
        'xiaohongshu': xhs_data,
        'weibo': weibo_data
    }
    
    # 保存结果
    filepath = save_results(results)
    print(f"✅ 数据已保存: {filepath}")
    
    # 生成并打印报告
    report = generate_report(results)
    print(report)
    
    return results

if __name__ == '__main__':
    main()

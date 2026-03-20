#!/usr/bin/env python3
"""
小红书热门话题抓取脚本 (Playwright 版)
使用浏览器自动化绕过反爬限制
"""

import json
import sys
import time
from datetime import datetime
from playwright.sync_api import sync_playwright

def fetch_xiaohongshu_hot_with_playwright():
    """使用 Playwright 抓取小红书热搜"""
    results = []
    
    try:
        with sync_playwright() as p:
            # 启动浏览器（无头模式）
            browser = p.chromium.launch(
                headless=True,
                args=[
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-accelerated-2d-canvas',
                    '--disable-gpu',
                    '--window-size=1920,1080',
                ]
            )
            
            # 创建新页面
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            )
            
            # 添加反检测脚本
            context.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
                Object.defineProperty(navigator, 'plugins', {
                    get: () => [1, 2, 3, 4, 5]
                });
            """)
            
            page = context.new_page()
            
            # 访问小红书搜索页面
            print("正在访问小红书...", file=sys.stderr)
            page.goto('https://www.xiaohongshu.com/search_result?keyword=%E7%83%AD%E9%97%A8', 
                     wait_until='networkidle', timeout=60000)
            
            # 等待页面加载
            time.sleep(3)
            
            # 尝试获取热搜数据
            # 小红书的热搜数据通常在页面的 JavaScript 变量中或需要通过 API 获取
            # 这里我们尝试从页面中提取热搜关键词
            
            # 方法1：尝试从页面中提取热搜关键词
            try:
                # 查找热搜相关的元素
                hot_items = page.locator('[class*="search"], [class*="hot"], [class*="trend"]').all()
                
                for i, item in enumerate(hot_items[:30], 1):
                    text = item.inner_text().strip()
                    if text and len(text) < 50:  # 过滤掉太长的文本
                        results.append({
                            'rank': i,
                            'keyword': text,
                            'hot_score': 0,
                            'timestamp': datetime.now().isoformat()
                        })
            except Exception as e:
                print(f"提取热搜数据时出错: {e}", file=sys.stderr)
            
            # 方法2：尝试从网络请求中获取数据
            # 监听网络响应
            try:
                # 访问热搜API
                page.goto('https://www.xiaohongshu.com/api/sns/web/v1/search/trending', 
                         wait_until='networkidle', timeout=30000)
                time.sleep(2)
                
                # 获取页面内容（可能是JSON）
                content = page.content()
                # 尝试提取JSON数据
                import re
                json_match = re.search(r'<pre[^>]*>(.*?)</pre>', content, re.DOTALL)
                if json_match:
                    json_str = json_match.group(1)
                    data = json.loads(json_str)
                    if data.get('data'):
                        results = []
                        for item in data['data'].get('queries', [])[:30]:
                            results.append({
                                'rank': item.get('rank', 0),
                                'keyword': item.get('query', ''),
                                'hot_score': item.get('heat', 0),
                                'timestamp': datetime.now().isoformat()
                            })
            except Exception as e:
                print(f"从API获取数据时出错: {e}", file=sys.stderr)
            
            # 关闭浏览器
            browser.close()
            
    except Exception as e:
        print(f"Playwright error: {e}", file=sys.stderr)
    
    return results

def search_xiaohongshu_keywords(keywords):
    """搜索指定关键词的热门笔记"""
    results = []
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                headless=True,
                args=['--no-sandbox', '--disable-setuid-sandbox']
            )
            
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            )
            
            page = context.new_page()
            
            for keyword in keywords:
                try:
                    from urllib.parse import quote
                    search_url = f"https://www.xiaohongshu.com/search_result?keyword={quote(keyword)}"
                    
                    print(f"正在搜索: {keyword}", file=sys.stderr)
                    page.goto(search_url, wait_until='networkidle', timeout=30000)
                    time.sleep(2)
                    
                    # 尝试获取笔记标题和互动数据
                    notes = []
                    try:
                        # 查找笔记卡片
                        note_cards = page.locator('div[class*="note"], div[class*="card"], a[class*="cover"]').all()[:5]
                        for card in note_cards:
                            try:
                                title = card.inner_text().strip()[:100]  # 限制长度
                                if title:
                                    notes.append(title)
                            except:
                                pass
                    except:
                        pass
                    
                    results.append({
                        'platform': 'xiaohongshu',
                        'keyword': keyword,
                        'search_url': search_url,
                        'sample_notes': notes,
                        'timestamp': datetime.now().isoformat()
                    })
                    
                except Exception as e:
                    print(f"搜索关键词 {keyword} 时出错: {e}", file=sys.stderr)
                    results.append({
                        'platform': 'xiaohongshu',
                        'keyword': keyword,
                        'error': str(e),
                        'timestamp': datetime.now().isoformat()
                    })
            
            browser.close()
            
    except Exception as e:
        print(f"Playwright search error: {e}", file=sys.stderr)
    
    return results

def main():
    """主函数"""
    keywords = sys.argv[1:] if len(sys.argv) > 1 else []
    
    output = {
        'source': 'xiaohongshu',
        'fetch_time': datetime.now().isoformat(),
        'method': 'playwright',
        'hot_topics': fetch_xiaohongshu_hot_with_playwright(),
    }
    
    if keywords:
        output['keyword_search'] = search_xiaohongshu_keywords(keywords)
    
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

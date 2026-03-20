#!/usr/bin/env python3
"""
小红书热门话题抓取脚本
用于抓取小红书热搜榜和指定话题的热门笔记
"""

import requests
import json
import re
import sys
from datetime import datetime
from urllib.parse import quote

# 小红书网页版API
XIAOHONGSHU_HOT_URL = "https://www.xiaohongshu.com/api/sns/web/v1/search/trending"

def fetch_xiaohongshu_hot():
    """获取小红书热搜榜"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.xiaohongshu.com/',
            'Accept': 'application/json, text/plain, */*',
        }
        
        response = requests.get(XIAOHONGSHU_HOT_URL, headers=headers, timeout=30)
        data = response.json()
        
        results = []
        if data.get('data'):
            for item in data['data'].get('queries', [])[:20]:  # 取前20条
                results.append({
                    'rank': item.get('rank', 0),
                    'keyword': item.get('query', ''),
                    'hot_score': item.get('heat', 0),
                    'timestamp': datetime.now().isoformat()
                })
        return results
    except Exception as e:
        print(f"Error fetching Xiaohongshu hot: {e}", file=sys.stderr)
        return []

def search_xiaohongshu_keywords(keywords):
    """搜索指定关键词的热门笔记"""
    results = []
    
    for keyword in keywords:
        try:
            # 小红书网页搜索
            search_url = f"https://www.xiaohongshu.com/search_result?keyword={quote(keyword)}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Referer': 'https://www.xiaohongshu.com/',
            }
            
            # 由于小红书反爬严格，这里记录搜索意图和关键词
            results.append({
                'platform': 'xiaohongshu',
                'keyword': keyword,
                'search_url': search_url,
                'note': '小红书API需要登录态，建议通过浏览器自动化或官方API获取数据',
                'timestamp': datetime.now().isoformat()
            })
            
        except Exception as e:
            print(f"Error searching keyword {keyword}: {e}", file=sys.stderr)
    
    return results

def main():
    """主函数"""
    keywords = sys.argv[1:] if len(sys.argv) > 1 else []
    
    output = {
        'source': 'xiaohongshu',
        'fetch_time': datetime.now().isoformat(),
        'hot_topics': fetch_xiaohongshu_hot(),
    }
    
    if keywords:
        output['keyword_search'] = search_xiaohongshu_keywords(keywords)
    
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

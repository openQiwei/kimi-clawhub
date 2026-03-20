#!/usr/bin/env python3
"""
微博热门话题抓取脚本
用于抓取微博热搜榜和指定话题的热门内容
"""

import requests
import json
import sys
from datetime import datetime
from urllib.parse import quote

# 微博热搜API
WEIBO_HOT_URL = "https://weibo.com/ajax/side/hotSearch"

def fetch_weibo_hot():
    """获取微博热搜榜"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://weibo.com/',
            'Accept': 'application/json, text/plain, */*',
        }
        
        response = requests.get(WEIBO_HOT_URL, headers=headers, timeout=30)
        data = response.json()
        
        results = []
        if data.get('data'):
            # 实时热搜
            realtime = data['data'].get('realtime', [])
            for item in realtime[:30]:  # 取前30条
                results.append({
                    'rank': item.get('rank', 0),
                    'keyword': item.get('word', ''),
                    'hot_score': item.get('raw_hot', 0),
                    'category': item.get('category', ''),
                    'label': item.get('label', ''),  # 爆/热/新等标签
                    'timestamp': datetime.now().isoformat()
                })
        return results
    except Exception as e:
        print(f"Error fetching Weibo hot: {e}", file=sys.stderr)
        return []

def search_weibo_topics(keywords):
    """获取指定话题的相关信息"""
    results = []
    
    for keyword in keywords:
        try:
            # 微博话题页面
            topic_url = f"https://s.weibo.com/weibo?q={quote(keyword)}"
            
            results.append({
                'platform': 'weibo',
                'keyword': keyword,
                'search_url': topic_url,
                'note': '微博详细内容需要登录态，建议使用weibo-crawler库或官方API',
                'timestamp': datetime.now().isoformat()
            })
            
        except Exception as e:
            print(f"Error searching keyword {keyword}: {e}", file=sys.stderr)
    
    return results

def main():
    """主函数"""
    keywords = sys.argv[1:] if len(sys.argv) > 1 else []
    
    output = {
        'source': 'weibo',
        'fetch_time': datetime.now().isoformat(),
        'hot_topics': fetch_weibo_hot(),
    }
    
    if keywords:
        output['keyword_search'] = search_weibo_topics(keywords)
    
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

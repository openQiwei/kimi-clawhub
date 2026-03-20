#!/usr/bin/env python3
"""
对话编辑助手 - 核心脚本
用于回顾、分析和编辑历史对话
"""

import os
import re
from datetime import datetime, timedelta
from pathlib import Path

WORKSPACE = "/root/.openclaw/workspace"
MEMORY_DIR = os.path.join(WORKSPACE, "memory")

def list_memory_files():
    """列出所有记忆文件"""
    if not os.path.exists(MEMORY_DIR):
        return []
    
    files = []
    for f in os.listdir(MEMORY_DIR):
        if f.endswith('.md') and f != 'README.md':
            files.append(f)
    return sorted(files, reverse=True)

def read_memory_file(filename):
    """读取指定记忆文件"""
    filepath = os.path.join(MEMORY_DIR, filename)
    if not os.path.exists(filepath):
        return None
    
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def search_by_keyword(keyword, limit=5):
    """按关键词搜索对话"""
    files = list_memory_files()
    results = []
    
    for filename in files[:limit]:
        content = read_memory_file(filename)
        if content and keyword.lower() in content.lower():
            # 找到包含关键词的段落
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if keyword.lower() in line.lower():
                    # 提取上下文
                    start = max(0, i - 2)
                    end = min(len(lines), i + 3)
                    context = '\n'.join(lines[start:end])
                    results.append({
                        'file': filename,
                        'context': context
                    })
                    break
    
    return results

def extract_key_points(content):
    """提取关键要点"""
    points = []
    
    # 提取 TODOs
    todo_pattern = r'- \[([ x])\] (.+)'
    todos = re.findall(todo_pattern, content)
    for status, todo in todos:
        points.append(f"{'✅' if status == 'x' else '⬜'} {todo}")
    
    # 提取用户要求
    user_patterns = [
        r'用户要求[:：](.+)',
        r'用户要求(.+)',
        r'用户[:：](.+?)要求'
    ]
    for pattern in user_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        for match in matches:
            points.append(f"📌 需求: {match.strip()}")
    
    # 提取重要决策
    decision_patterns = [
        r'已(创建|更新|删除|设置|确认)(.+)',
        r'决定(.+)',
        r'选择(.+)'
    ]
    for pattern in decision_patterns:
        matches = re.findall(pattern, content)
        for match in matches:
            points.append(f"🎯 决策: {match}")
    
    return points

def generate_edit_suggestions(content):
    """生成编辑建议"""
    suggestions = []
    
    # 检查是否有TODO未完成
    if '- [ ]' in content:
        suggestions.append("有未完成的TODO项，建议跟进")
    
    # 检查是否有报错但未解决
    if 'error' in content.lower() or '失败' in content:
        suggestions.append("历史记录中有报错，建议检查是否已解决")
    
    # 检查信息完整性
    if len(content) < 500:
        suggestions.append("对话记录较短，可能需要补充更多细节")
    
    # 检查是否有后续跟进
    if '后续' not in content and '跟进' not in content:
        suggestions.append("建议添加后续跟进计划")
    
    return suggestions

def format_as_report(content, title="对话摘要"):
    """格式化为报告"""
    lines = [
        f"# {title}",
        "",
        "## 关键要点",
        ""
    ]
    
    points = extract_key_points(content)
    if points:
        for point in points[:10]:  # 最多10条
            lines.append(f"- {point}")
    else:
        lines.append("- 无明确要点记录")
    
    lines.extend(["", "## 编辑建议", ""])
    
    suggestions = generate_edit_suggestions(content)
    if suggestions:
        for suggestion in suggestions:
            lines.append(f"- {suggestion}")
    else:
        lines.append("- 记录完整，无需修改")
    
    lines.extend(["", "## 原始内容", ""])
    lines.append("```")
    lines.append(content[:2000] + "..." if len(content) > 2000 else content)
    lines.append("```")
    
    return '\n'.join(lines)

def main():
    """主函数 - 命令行入口"""
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python3 conversation_editor.py <command> [args]")
        print("")
        print("命令:")
        print("  list                  列出所有记忆文件")
        print("  read <filename>       读取指定文件")
        print("  search <keyword>      按关键词搜索")
        print("  summary <filename>    生成摘要报告")
        print("  suggest <filename>    生成编辑建议")
        return
    
    command = sys.argv[1]
    
    if command == "list":
        files = list_memory_files()
        print("📚 历史对话记录:")
        for i, f in enumerate(files, 1):
            print(f"  {i}. {f}")
    
    elif command == "read" and len(sys.argv) >= 3:
        filename = sys.argv[2]
        content = read_memory_file(filename)
        if content:
            print(content)
        else:
            print(f"❌ 文件不存在: {filename}")
    
    elif command == "search" and len(sys.argv) >= 3:
        keyword = sys.argv[2]
        results = search_by_keyword(keyword)
        if results:
            print(f"🔍 关键词 '{keyword}' 的搜索结果:")
            for r in results:
                print(f"\n📄 {r['file']}:")
                print(r['context'])
        else:
            print(f"❌ 未找到包含 '{keyword}' 的记录")
    
    elif command == "summary" and len(sys.argv) >= 3:
        filename = sys.argv[2]
        content = read_memory_file(filename)
        if content:
            report = format_as_report(content, f"{filename} 摘要")
            print(report)
        else:
            print(f"❌ 文件不存在: {filename}")
    
    elif command == "suggest" and len(sys.argv) >= 3:
        filename = sys.argv[2]
        content = read_memory_file(filename)
        if content:
            suggestions = generate_edit_suggestions(content)
            print(f"📝 {filename} 的编辑建议:")
            for suggestion in suggestions:
                print(f"  • {suggestion}")
        else:
            print(f"❌ 文件不存在: {filename}")
    
    else:
        print("❌ 未知命令或参数不足")

if __name__ == "__main__":
    main()

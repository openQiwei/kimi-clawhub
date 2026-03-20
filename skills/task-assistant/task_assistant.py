#!/usr/bin/env python3
"""
任务助理 - 核心脚本
管理任务、待办事项和提醒
"""

import os
import json
import uuid
from datetime import datetime, timedelta
from pathlib import Path

WORKSPACE = "/root/.openclaw/workspace"
DATA_DIR = os.path.join(WORKSPACE, "data")
TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")

def ensure_data_dir():
    """确保数据目录存在"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'w', encoding='utf-8') as f:
            json.dump({"tasks": [], "completed": []}, f)

def load_tasks():
    """加载所有任务"""
    ensure_data_dir()
    with open(TASKS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_tasks(data):
    """保存任务数据"""
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_task(title, description="", priority="medium", category="general", due_date=None):
    """添加新任务"""
    data = load_tasks()
    
    task = {
        "id": f"task_{uuid.uuid4().hex[:8]}",
        "title": title,
        "description": description,
        "priority": priority,
        "category": category,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "due_date": due_date,
        "reminder": {"enabled": False}
    }
    
    data["tasks"].append(task)
    save_tasks(data)
    
    return task

def list_tasks(status="pending", priority=None, category=None):
    """列出任务"""
    data = load_tasks()
    tasks = data.get("tasks", []) + data.get("completed", [])
    
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    if priority:
        tasks = [t for t in tasks if t["priority"] == priority]
    if category:
        tasks = [t for t in tasks if t["category"] == category]
    
    # 按优先级排序：high > medium > low
    priority_order = {"high": 0, "medium": 1, "low": 2}
    tasks.sort(key=lambda x: priority_order.get(x["priority"], 3))
    
    return tasks

def complete_task(task_id):
    """完成任务"""
    data = load_tasks()
    
    for i, task in enumerate(data["tasks"]):
        if task["id"] == task_id:
            task["status"] = "completed"
            task["completed_at"] = datetime.now().isoformat()
            data["tasks"].pop(i)
            data["completed"].append(task)
            save_tasks(data)
            return task
    
    return None

def delete_task(task_id):
    """删除任务"""
    data = load_tasks()
    
    for i, task in enumerate(data["tasks"]):
        if task["id"] == task_id:
            data["tasks"].pop(i)
            save_tasks(data)
            return task
    
    for i, task in enumerate(data["completed"]):
        if task["id"] == task_id:
            data["completed"].pop(i)
            save_tasks(data)
            return task
    
    return None

def get_stats():
    """获取任务统计"""
    data = load_tasks()
    pending = len([t for t in data["tasks"] if t["status"] == "pending"])
    completed = len(data.get("completed", []))
    high_priority = len([t for t in data["tasks"] if t["priority"] == "high" and t["status"] == "pending"])
    
    return {
        "pending": pending,
        "completed": completed,
        "high_priority": high_priority,
        "total": pending + completed
    }

def format_task_list(tasks, title="任务列表"):
    """格式化任务列表输出"""
    if not tasks:
        return f"📋 {title}\n\n暂无任务"
    
    lines = [f"📋 {title}\n"]
    
    for task in tasks:
        status_emoji = "✅" if task["status"] == "completed" else "⬜"
        priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(task["priority"], "⚪")
        
        lines.append(f"{status_emoji} {priority_emoji} [{task['id']}] {task['title']}")
        if task.get("due_date"):
            lines.append(f"   📅 截止: {task['due_date'][:10]}")
        if task.get("description"):
            lines.append(f"   📝 {task['description'][:50]}")
        lines.append("")
    
    return "\n".join(lines)

def format_stats():
    """格式化统计信息"""
    stats = get_stats()
    return f"""📊 任务统计

⬜ 待完成: {stats['pending']}
✅ 已完成: {stats['completed']}
🔴 高优先级: {stats['high_priority']}
📈 总计: {stats['total']}
"""

def main():
    """主函数 - 命令行入口"""
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python3 task_assistant.py <command> [args]")
        print("")
        print("命令:")
        print("  add <title> [desc] [priority] [category]  添加任务")
        print("  list [status] [priority] [category]        列出任务")
        print("  complete <task_id>                         完成任务")
        print("  delete <task_id>                           删除任务")
        print("  stats                                      查看统计")
        print("")
        print("示例:")
        print('  python3 task_assistant.py add "学习PPT美化" "学习配色和版式设计" high 技能')
        print('  python3 task_assistant.py list')
        print('  python3 task_assistant.py complete task_abc123')
        return
    
    command = sys.argv[1]
    
    if command == "add" and len(sys.argv) >= 3:
        title = sys.argv[2]
        desc = sys.argv[3] if len(sys.argv) > 3 else ""
        priority = sys.argv[4] if len(sys.argv) > 4 else "medium"
        category = sys.argv[5] if len(sys.argv) > 5 else "general"
        
        task = add_task(title, desc, priority, category)
        print(f"✅ 任务已添加")
        print(f"🆔 ID: {task['id']}")
        print(f"📌 标题: {task['title']}")
        print(f"🔴 优先级: {task['priority']}")
    
    elif command == "list":
        status = sys.argv[2] if len(sys.argv) > 2 else "pending"
        priority = sys.argv[3] if len(sys.argv) > 3 else None
        category = sys.argv[4] if len(sys.argv) > 4 else None
        
        tasks = list_tasks(status, priority, category)
        print(format_task_list(tasks))
    
    elif command == "complete" and len(sys.argv) >= 3:
        task_id = sys.argv[2]
        task = complete_task(task_id)
        if task:
            print(f"✅ 任务已完成: {task['title']}")
        else:
            print(f"❌ 任务未找到: {task_id}")
    
    elif command == "delete" and len(sys.argv) >= 3:
        task_id = sys.argv[2]
        task = delete_task(task_id)
        if task:
            print(f"🗑️ 任务已删除: {task['title']}")
        else:
            print(f"❌ 任务未找到: {task_id}")
    
    elif command == "stats":
        print(format_stats())
    
    else:
        print("❌ 未知命令或参数不足")

if __name__ == "__main__":
    main()

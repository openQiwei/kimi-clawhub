# Task Assistant Skill

任务助理技能 - 帮助用户管理任务、待办事项和提醒。

## 功能

1. **添加任务** - 记录新的待办事项
2. **查看任务** - 列出所有任务，支持筛选
3. **完成任务** - 标记任务为已完成
4. **设置提醒** - 为任务设置定时提醒（集成cron）
5. **优先级管理** - 高/中/低优先级分类
6. **任务分类** - 按项目/类别组织任务

## 使用方式

触发词：
- "添加任务"
- "我的待办"
- "设置提醒"
- "完成任务"
- "查看TODO"

## 工作流程

```
用户请求管理任务
    ↓
识别意图（添加/查看/完成/提醒）
    ↓
操作任务数据（保存到tasks.json）
    ↓
如需提醒，创建cron任务
    ↓
反馈结果
```

## 数据存储

任务数据保存在：`/root/.openclaw/workspace/data/tasks.json`

格式：
```json
{
  "tasks": [
    {
      "id": "task_001",
      "title": "任务标题",
      "description": "详细描述",
      "priority": "high/medium/low",
      "category": "分类",
      "status": "pending/completed",
      "created_at": "2026-03-04T10:00:00",
      "due_date": "2026-03-05T18:00:00",
      "reminder": {
        "enabled": true,
        "cron_id": "xxx"
      }
    }
  ]
}
```

## 依赖

- Python 标准库
- cron 工具（用于提醒功能）

## 作者

Kimi Claw

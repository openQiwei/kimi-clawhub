#!/usr/bin/env python3
"""
Apple Watch 控制脚本
通过 Shortcuts 或 SSH 控制 Apple Watch
"""

import subprocess
import json
import sys
import os

CONFIG_FILE = os.path.join(os.path.dirname(__file__), "config.json")

def load_config():
    """加载配置"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def run_shortcut(shortcut_name, params=None):
    """运行 Shortcuts 快捷指令"""
    try:
        cmd = ["shortcuts", "run", shortcut_name]
        if params:
            cmd.extend(params)
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return {"success": True, "output": result.stdout}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}

def find_watch():
    """查找 Apple Watch - 触发响铃"""
    print("🔍 正在查找 Apple Watch...")
    result = run_shortcut("Find My Watch")
    if result["success"]:
        print("✅ 已触发手表响铃")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")
        print("💡 提示: 确保已在 Shortcuts App 中创建 'Find My Watch' 快捷指令")

def send_notification(title, message):
    """发送通知到 Apple Watch"""
    print(f"📱 发送通知: {title}")
    result = run_shortcut("Send to Watch", [title, message])
    if result["success"]:
        print("✅ 通知已发送")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")

def control_music(action):
    """控制音乐播放"""
    actions = {
        "play": "播放",
        "pause": "暂停",
        "next": "下一首",
        "prev": "上一首"
    }
    
    action_name = actions.get(action, action)
    print(f"🎵 音乐{action_name}...")
    
    result = run_shortcut(f"Music {action.capitalize()}")
    if result["success"]:
        print(f"✅ 已{action_name}")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")

def start_workout(workout_type, minutes=None):
    """启动运动模式"""
    workout_types = {
        "running": "户外跑步",
        "walking": "户外步行",
        "cycling": "骑行",
        "swimming": "游泳",
        "yoga": "瑜伽",
        "strength": "力量训练"
    }
    
    type_name = workout_types.get(workout_type, workout_type)
    print(f"🏃 启动运动: {type_name}")
    
    params = [type_name]
    if minutes:
        params.append(str(minutes))
    
    result = run_shortcut("Start Workout", params)
    if result["success"]:
        print(f"✅ 已开始 {type_name}")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")

def get_health_data(data_type):
    """获取健康数据"""
    data_types = {
        "heart_rate": "心率",
        "steps": "步数",
        "calories": "卡路里",
        "sleep": "睡眠"
    }
    
    type_name = data_types.get(data_type, data_type)
    print(f"💚 获取{type_name}数据...")
    
    result = run_shortcut(f"Get {data_type.replace('_', ' ').title()}")
    if result["success"]:
        print(f"✅ {type_name}: {result['output']}")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")

def check_status():
    """检查手表状态"""
    print("⌚ 检查 Apple Watch 状态...")
    result = run_shortcut("Watch Status")
    if result["success"]:
        print(f"✅ 状态: {result['output']}")
    else:
        print(f"❌ 失败: {result.get('error', '未知错误')}")

def setup_shortcuts_guide():
    """显示快捷指令设置指南"""
    guide = """
📱 Apple Watch 快捷指令设置指南

需要在 iPhone Shortcuts App 中创建以下快捷指令：

1️⃣ Find My Watch (查找手表)
   - 操作: Play Sound on Apple Watch
   
2️⃣ Send to Watch (发送通知)
   - 输入: 文本
   - 操作: Show Notification on Apple Watch
   
3️⃣ Music Play/Pause/Next/Prev (音乐控制)
   - 操作: Control Music on Apple Watch
   
4️⃣ Start Workout (启动运动)
   - 输入: 运动类型、时长(可选)
   - 操作: Start Workout on Apple Watch
   
5️⃣ Get Health Data (获取健康数据)
   - 操作: Get Health Sample
   
6️⃣ Watch Status (手表状态)
   - 操作: Get Battery Level, Get Device Details

⚠️ 注意: 
- 快捷指令名称必须完全匹配
- Mac 需要与 iPhone 使用相同 Apple ID
- 开启 iCloud Shortcuts 同步
"""
    print(guide)

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: python3 applewatch.py <command> [args]")
        print("")
        print("命令:")
        print("  find                          查找手表（触发响铃）")
        print("  notify <title> <message>      发送通知")
        print("  music <play/pause/next/prev>  控制音乐")
        print("  workout <type> [minutes]      启动运动")
        print("  health <heart_rate/steps/...> 获取健康数据")
        print("  status                        检查手表状态")
        print("  setup                         显示设置指南")
        print("")
        print("示例:")
        print('  python3 applewatch.py find')
        print('  python3 applewatch.py notify "提醒" "该喝水了"')
        print('  python3 applewatch.py music play')
        print('  python3 applewatch.py workout running 30')
        return
    
    command = sys.argv[1]
    
    if command == "find":
        find_watch()
    
    elif command == "notify" and len(sys.argv) >= 4:
        send_notification(sys.argv[2], sys.argv[3])
    
    elif command == "music" and len(sys.argv) >= 3:
        control_music(sys.argv[2])
    
    elif command == "workout" and len(sys.argv) >= 3:
        minutes = int(sys.argv[3]) if len(sys.argv) > 3 else None
        start_workout(sys.argv[2], minutes)
    
    elif command == "health" and len(sys.argv) >= 3:
        get_health_data(sys.argv[2])
    
    elif command == "status":
        check_status()
    
    elif command == "setup":
        setup_shortcuts_guide()
    
    else:
        print("❌ 未知命令或参数不足")
        print("运行 'python3 applewatch.py' 查看帮助")

if __name__ == "__main__":
    main()

# Apple Watch Skill

Apple Watch 控制技能 - 通过 Shortcuts 快捷指令或 AppleScript 控制 Apple Watch 功能。

## 功能

1. **查找手表** - 触发 Apple Watch 响铃
2. **发送通知** - 向手表发送自定义通知
3. **控制音乐** - 播放/暂停/切换音乐
4. **设置闹钟** - 在手表上设置闹钟
5. **启动运动模式** - 开始指定运动类型
6. **获取健康数据** - 读取心率、步数等数据
7. **手表状态** - 检查电量、连接状态

## 使用方法

### 方式一：Shortcuts 快捷指令（推荐）

在 iPhone 或 Mac 上创建 Shortcuts，通过 URL Scheme 或 SSH 触发。

### 方式二：AppleScript / Shortcuts CLI

使用 `shortcuts` 命令行工具运行快捷指令。

### 方式三：WatchConnectivity

通过配套 iOS App 与手表通信（需要开发）。

## 前置要求

1. **Mac/iPhone** 与 Apple Watch 配对
2. **开启 Shortcuts 同步** - iPhone 和 Mac 使用相同 Apple ID
3. **安装 Shortcuts CLI**（Mac）: `brew install shortcuts`
4. **开启 SSH**（远程控制时需要）

## 配置

编辑 `config.json`：

```json
{
  "device_name": "你的Apple Watch名称",
  "iphone_ip": "iPhone的IP地址（远程控制）",
  "ssh_user": "SSH用户名",
  "shortcuts_path": "/usr/local/bin/shortcuts"
}
```

## 命令示例

```bash
# 查找手表
python3 applewatch.py find

# 发送通知
python3 applewatch.py notify "会议提醒" "10分钟后开会"

# 控制音乐
python3 applewatch.py music play
python3 applewatch.py music pause
python3 applewatch.py music next

# 启动运动
python3 applewatch.py workout "户外跑步" 30

# 获取健康数据
python3 applewatch.py health heart_rate
python3 applewatch.py health steps

# 检查手表状态
python3 applewatch.py status
```

## 快捷指令模板

需要在 iPhone Shortcuts App 中创建以下快捷指令：

1. **Find My Watch** - 触发手表响铃
2. **Send Notification** - 接收文本参数并发送到手表
3. **Control Music** - 播放控制
4. **Start Workout** - 运动模式
5. **Get Health Data** - 获取健康数据

## 依赖

- Python 3.7+
- Shortcuts CLI (Mac)
- 或 SSH 访问 iPhone (越狱)
- 或 WatchConnectivity API (需要开发 iOS App)

## 限制

- 由于 Apple 安全限制，直接控制手表需要 Shortcuts 作为桥梁
- 部分功能需要 iPhone 作为中介
- 健康数据访问需要 HealthKit 权限

## 作者

Kimi Claw

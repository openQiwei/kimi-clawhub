#!/bin/bash
# 硅基公司·快速启动脚本
# Usage: ./quick-start.sh "产品名" "规格" "IP" "目标年龄"

set -e

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 参数检查
if [ $# -lt 3 ]; then
    echo "用法: ./quick-start.sh \"产品名\" \"规格\" \"IP\" [目标年龄]"
    echo "示例: ./quick-start.sh \"益生菌山楂棒\" \"60g自立袋\" \"小猪佩奇\" \"3-12岁\""
    exit 1
fi

PRODUCT_NAME="$1"
SPEC="$2"
IP="$3"
TARGET_AGE="${4:-3-12岁}"
CATEGORY="山楂零食"
TIMELINE="3个月后上市"
BUDGET="成本控制在8元以内"

# 生成时间戳和项目ID
TIMESTAMP=$(date -Iseconds)
DATE_STR=$(date +%Y%m%d)
SEQ=$(date +%H%M%S | tail -c 3)
PROJECT_ID="SNACK-${DATE_STR}-${SEQ}"
DELIVERY_DATE=$(date -d "+72 hours" -Iseconds)

echo -e "${BLUE}═══════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   🚀 硅基公司·新产品快速启动${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════${NC}"
echo ""
echo -e "${YELLOW}项目信息:${NC}"
echo "  产品名: $PRODUCT_NAME"
echo "  规格: $SPEC"
echo "  IP: $IP"
echo "  目标年龄: $TARGET_AGE"
echo "  项目ID: $PROJECT_ID"
echo ""

# 创建项目目录
PROJECT_DIR="/root/.openclaw/workspace/silicon-snack-corp/projects/${PROJECT_ID}"
mkdir -p "$PROJECT_DIR"

# 生成PRD
echo -e "${BLUE}📋 生成产品需求文档...${NC}"

PRD_FILE="$PROJECT_DIR/PRD-${PROJECT_ID}.json"
cat > "$PRD_FILE" << EOF
{
  "timestamp": "$TIMESTAMP",
  "project_id": "$PROJECT_ID",
  "project_name": "$PRODUCT_NAME",
  "initiated_by": "Luna",
  "status": "INITIATED",
  "requirements": {
    "product_name": "$PRODUCT_NAME",
    "package_type": "$SPEC",
    "target_age": "$TARGET_AGE",
    "product_category": "$CATEGORY",
    "ip": "$IP",
    "budget": "$BUDGET",
    "timeline": "$TIMELINE"
  },
  "task_allocation": {
    "phase_1_research": {
      "duration": "24h",
      "tasks": [
        {"agent": "Zoe/M1", "task": "竞品市场调研", "priority": "high"},
        {"agent": "Kai/C1", "task": "配方合规预筛查", "priority": "high"},
        {"agent": "Milo/R1", "task": "技术可行性评估", "priority": "medium"}
      ]
    },
    "phase_2_design": {
      "duration": "48h",
      "tasks": [
        {"agent": "Milo/R1", "task": "配方设计", "priority": "high"},
        {"agent": "Milo/R2", "task": "口感评估", "priority": "medium"},
        {"agent": "Milo/R3", "task": "包装方案设计", "priority": "high"},
        {"agent": "Zoe/M2", "task": "品牌定位", "priority": "high"},
        {"agent": "Zoe/M3", "task": "定价策略", "priority": "medium"},
        {"agent": "Kai/C1", "task": "配方合规确认", "priority": "high"},
        {"agent": "Kai/C2", "task": "标签审核", "priority": "medium"}
      ]
    },
    "phase_3_integration": {
      "duration": "24h",
      "tasks": [
        {"agent": "Luna", "task": "方案整合与双重逻辑验证", "priority": "high"}
      ]
    }
  },
  "expected_delivery": "$DELIVERY_DATE",
  "compliance_check": "待执行",
  "dual_logic_check": "待验证: 孩子喜欢 + 家长放心"
}
EOF

echo -e "${GREEN}✅ PRD已生成: $PRD_FILE${NC}"

# 创建任务清单
echo -e "${BLUE}📋 创建任务清单...${NC}"

TASK_FILE="$PROJECT_DIR/TASKS-${PROJECT_ID}.md"
cat > "$TASK_FILE" << EOF
# 项目任务清单 - $PRODUCT_NAME
**项目ID**: $PROJECT_ID  
**启动时间**: $TIMESTAMP

## Phase 1: 调研 (24小时)

### Zoe/M1 - 竞品市场调研
- [ ] 分析$SPEC规格竞品
- [ ] 价格带定位
- [ ] 消费者洞察

### Kai/C1 - 合规预筛查
- [ ] GB 2760-2024审查
- [ ] 配料合规性
- [ ] 标签要求

### Milo/R1 - 技术可行性
- [ ] 工艺评估
- [ ] 成本估算
- [ ] 设备需求

## Phase 2: 设计 (48小时)

### Milo/R1 - 配方设计
- [ ] 基础配方
- [ ] 营养成分
- [ ] 工艺参数

### Milo/R3 - 包装设计
- [ ] 结构方案
- [ ] 视觉设计
- [ ] IP应用

### Zoe/M2 - 品牌定位
- [ ] 核心卖点
- [ ] 双用户策略
- [ ] 文案策划

### Zoe/M3 - 定价策略
- [ ] 成本分析
- [ ] 价格测试
- [ ] 渠道利润

### Kai/C1/C2 - 合规确认
- [ ] 配方终审
- [ ] 标签设计
- [ ] 声称审核

## Phase 3: 整合 (24小时)

### Luna - 方案汇总
- [ ] 各模块整合
- [ ] 双重逻辑验证
- [ ] 最终交付

---

**预计完成**: $DELIVERY_DATE
EOF

echo -e "${GREEN}✅ 任务清单已创建: $TASK_FILE${NC}"

# 输出总结
echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   ✅ 项目启动成功！${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════${NC}"
echo ""
echo -e "${YELLOW}项目文件:${NC}"
echo "  📄 PRD: $PRD_FILE"
echo "  📋 任务: $TASK_FILE"
echo "  📁 目录: $PROJECT_DIR"
echo ""
echo -e "${YELLOW}下一步:${NC}"
echo "  1. 召唤Zoe/M1开始竞品调研"
echo "  2. 召唤Kai/C1进行合规预筛查"
echo "  3. 召唤Milo/R1评估技术可行性"
echo ""
echo -e "${BLUE}硅基公司AI军团已就绪！${NC}"

# 记录到项目日志
LOG_FILE="/root/.openclaw/workspace/silicon-snack-corp/projects/project-log.md"
echo "| $(date +%Y-%m-%d) | $PROJECT_ID | $PRODUCT_NAME | $SPEC | $IP | 已启动 |" >> "$LOG_FILE" 2>/dev/null || true
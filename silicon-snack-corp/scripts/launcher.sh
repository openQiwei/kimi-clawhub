#!/bin/bash
# 硅基公司·AI军团启动脚本
# Silicon Snack Corp - AI Legion Launcher

echo "═══════════════════════════════════════════════════════════════"
echo "                    🏢 硅基公司·AI军团"
echo "              Silicon Snack Corp AI Legion"
echo "═══════════════════════════════════════════════════════════════"
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 显示菜单
show_menu() {
    echo "请选择操作："
    echo ""
    echo -e "${GREEN}1.${NC} 启动新产品项目"
    echo -e "${GREEN}2.${NC} 查看项目状态"
    echo -e "${GREEN}3.${NC} 竞品紧急响应"
    echo -e "${GREEN}4.${NC} 合规快速审查"
    echo -e "${GREEN}5.${NC} 查看Agent列表"
    echo -e "${RED}0.${NC} 退出"
    echo ""
}

# 启动新项目
start_project() {
    echo ""
    echo "🚀 启动新产品项目"
    echo "─────────────────────────────────────"
    
    # 检查Python
    if ! command -v python3 &> /dev/null; then
        echo "❌ 错误: 未安装Python3"
        exit 1
    fi
    
    # 询问产品信息
    read -p "产品名称: " product_name
    read -p "目标年龄(如3-12岁): " target_age
    read -p "使用IP(小猪佩奇/小马宝莉/宝可梦/无): " ip
    read -p "目标价格(元/袋): " price
    
    # 创建需求文件
    req_file="project_$(date +%Y%m%d_%H%M%S).json"
    cat > "$req_file" << EOF
{
  "product_name": "$product_name",
  "category": "山楂零食",
  "target_age": "$target_age",
  "ip": "$ip",
  "target_price": "$price",
  "budget": "成本≤$(echo "scale=0; $price * 0.5 / 1" | bc)元/袋",
  "timeline": "3个月后上市",
  "must_have": ["清洁标签", "独立包装"],
  "must_not_have": ["人工色素", "防腐剂"]
}
EOF
    
    echo ""
    echo "📋 需求文件已创建: $req_file"
    echo "🤖 启动AI军团工作流..."
    echo ""
    
    python3 scripts/workflow.py "$req_file"
}

# 查看Agent列表
list_agents() {
    echo ""
    echo "🤖 硅基公司·AI军团成员"
    echo "═══════════════════════════════════════════════════════════════"
    echo ""
    
    echo -e "${BLUE}【中枢】${NC}"
    echo "  Luna (首席执行官)         - 需求拆解、任务调度、结果汇总"
    echo ""
    
    echo -e "${BLUE}【产品研发部】总监: Milo${NC}"
    echo "  R1 (配方研发)             - 配方设计、营养成分、成本估算"
    echo "  R2 (口感测试)             - 感官评估、口味优化"
    echo "  R3 (包装设计)             - 包装结构、视觉设计、IP应用"
    echo ""
    
    echo -e "${BLUE}【市场运营部】总监: Zoe${NC}"
    echo "  M1 (市场调研)             - 竞品分析、趋势洞察"
    echo "  M2 (品牌策划)             - 品牌定位、卖点提炼"
    echo "  M3 (渠道推广)             - 渠道策略、促销规划"
    echo ""
    
    echo -e "${BLUE}【合规质量部】总监: Kai${NC}"
    echo "  C1 (食品安全合规)         - 配方合规、工艺合规"
    echo "  C2 (标签合规)             - 标签审核、声称合规"
    echo "  C3 (质量检测)             - 质控方案、供应商审核"
    echo ""
}

# 快速召唤Agent
quick_summon() {
    echo ""
    echo "⚡ Agent快速召唤指南"
    echo "═══════════════════════════════════════════════════════════════"
    echo ""
    echo "输入以下指令快速召唤Agent:"
    echo ""
    echo -e "${YELLOW}市场调研:${NC}    @Zoe/M1 分析山楂品类最新趋势"
    echo -e "${YELLOW}配方设计:${NC}    @Milo/R1 设计低糖果丹皮配方"
    echo -e "${YELLOW}合规审查:${NC}    @Kai/C1 审查以下配方是否合规..."
    echo -e "${YELLOW}包装设计:${NC}    @Milo/R3 设计小马宝莉联名包装"
    echo -e "${YELLOW}渠道策略:${NC}    @Zoe/M3 制定学校周边渠道策略"
    echo -e "${YELLOW}项目启动:${NC}    @Luna 启动新产品项目..."
    echo ""
}

# 主循环
while true; do
    show_menu
    read -p "请输入选项 [0-5]: " choice
    
    case $choice in
        1)
            start_project
            ;;
        2)
            echo ""
            echo "📊 项目状态功能开发中..."
            ;;
        3)
            echo ""
            echo "🚨 竞品紧急响应功能开发中..."
            ;;
        4)
            echo ""
            echo "✅ 合规快速审查功能开发中..."
            ;;
        5)
            list_agents
            ;;
        0)
            echo ""
            echo "👋 再见！硅基公司随时待命。"
            exit 0
            ;;
        *)
            echo ""
            echo "❌ 无效选项，请重试"
            ;;
    esac
    
    echo ""
    read -p "按回车键继续..."
done
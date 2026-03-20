#!/usr/bin/env python3
"""
硅基公司·产品开发工作流脚本
Silicon Snack Corp - Product Development Workflow

用途：自动化产品开发流程，协调各Agent协作
作者：硅基公司AI军团
版本：1.0.0
"""

import json
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class ProductDevelopmentWorkflow:
    """产品开发工作流管理器"""
    
    def __init__(self, project_name: str):
        self.project_name = project_name
        self.project_id = f"SNACK-{datetime.now().strftime('%Y%m%d')}-{hash(project_name) % 10000:04d}"
        self.status = "INIT"
        self.tasks = []
        self.outputs = {}
        
    def start_project(self, requirements: Dict) -> Dict:
        """启动新产品项目"""
        print(f"🚀 启动项目: {self.project_name}")
        print(f"📋 项目ID: {self.project_id}")
        
        # Luna拆解需求
        prd = self._create_prd(requirements)
        
        # 分配任务
        self.tasks = self._assign_tasks(prd)
        
        return {
            "project_id": self.project_id,
            "prd": prd,
            "tasks": self.tasks,
            "status": "RUNNING"
        }
    
    def _create_prd(self, requirements: Dict) -> Dict:
        """Luna创建产品需求文档"""
        prd = {
            "project_name": self.project_name,
            "project_id": self.project_id,
            "created_at": datetime.now().isoformat(),
            "requirements": requirements,
            "target_users": {
                "children": {
                    "age_range": requirements.get("target_age", "3-16岁"),
                    "preferences": requirements.get("children_preferences", [])
                },
                "parents": {
                    "concerns": ["安全", "健康", "配料表", "价格"],
                    "purchase_drivers": requirements.get("parent_drivers", [])
                }
            },
            "constraints": {
                "budget": requirements.get("budget", "未设定"),
                "timeline": requirements.get("timeline", "3个月"),
                "must_have": requirements.get("must_have", []),
                "must_not_have": requirements.get("must_not_have", [])
            },
            "ip_requirements": requirements.get("ip", None),
            "compliance_requirements": [
                "GB 2760-2024",
                "GB 7718-2025",
                "校园周边食品限制"
            ]
        }
        return prd
    
    def _assign_tasks(self, prd: Dict) -> List[Dict]:
        """Luna向各Agent分配任务"""
        tasks = []
        base_time = datetime.now()
        
        # 阶段1：并行调研（24小时）
        tasks.extend([
            {
                "id": "T001",
                "agent": "Zoe/M1",
                "name": "竞品市场调研",
                "description": f"分析{prd['requirements'].get('category', '目标品类')}竞品动态",
                "deadline": (base_time + timedelta(hours=24)).isoformat(),
                "dependencies": [],
                "priority": "high"
            },
            {
                "id": "T002",
                "agent": "Kai/C1",
                "name": "法规合规预筛查",
                "description": "审查目标品类的合规要求",
                "deadline": (base_time + timedelta(hours=24)).isoformat(),
                "dependencies": [],
                "priority": "high"
            },
            {
                "id": "T003",
                "agent": "Milo/R1",
                "name": "技术可行性初判",
                "description": "评估配方技术难度与成本",
                "deadline": (base_time + timedelta(hours=24)).isoformat(),
                "dependencies": [],
                "priority": "medium"
            }
        ])
        
        # 阶段2：方案设计（48小时，依赖调研结果）
        tasks.extend([
            {
                "id": "T004",
                "agent": "Milo/R1",
                "name": "配方设计",
                "description": "设计产品配方与营养成分",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T002", "T003"],
                "priority": "high"
            },
            {
                "id": "T005",
                "agent": "Milo/R2",
                "name": "口感评估",
                "description": "设计口感维度与测试方案",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T004"],
                "priority": "medium"
            },
            {
                "id": "T006",
                "agent": "Milo/R3",
                "name": "包装设计概念",
                "description": "设计包装结构与视觉方向",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T001"],
                "priority": "medium"
            },
            {
                "id": "T007",
                "agent": "Zoe/M2",
                "name": "品牌定位",
                "description": "提炼核心卖点与品牌故事",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T001"],
                "priority": "high"
            },
            {
                "id": "T008",
                "agent": "Zoe/M3",
                "name": "渠道定价策略",
                "description": "制定渠道策略与价格体系",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T001", "T004"],
                "priority": "medium"
            },
            {
                "id": "T009",
                "agent": "Kai/C1",
                "name": "配方合规确认",
                "description": "审核配方合规性",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T004"],
                "priority": "high"
            },
            {
                "id": "T010",
                "agent": "Kai/C2",
                "name": "标签预审核",
                "description": "审核标签设计方案",
                "deadline": (base_time + timedelta(hours=48)).isoformat(),
                "dependencies": ["T006", "T009"],
                "priority": "medium"
            }
        ])
        
        # 阶段3：方案整合（24小时）
        tasks.append({
            "id": "T011",
            "agent": "Luna",
            "name": "方案整合与评审",
            "description": "汇总各Agent输出，形成最终方案",
            "deadline": (base_time + timedelta(hours=72)).isoformat(),
            "dependencies": ["T005", "T006", "T007", "T008", "T009", "T010"],
            "priority": "high"
        })
        
        return tasks
    
    def generate_report(self) -> Dict:
        """生成项目报告"""
        return {
            "project_id": self.project_id,
            "project_name": self.project_name,
            "status": self.status,
            "summary": {
                "total_tasks": len(self.tasks),
                "completed": len([t for t in self.tasks if t.get("status") == "done"]),
                "pending": len([t for t in self.tasks if t.get("status") != "done"])
            },
            "tasks": self.tasks,
            "outputs": self.outputs
        }

def main():
    """主函数 - 命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python workflow.py <项目需求JSON文件>")
        print("示例: python workflow.py project_req.json")
        sys.exit(1)
    
    # 读取需求文件
    req_file = sys.argv[1]
    try:
        with open(req_file, 'r', encoding='utf-8') as f:
            requirements = json.load(f)
    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 {req_file}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"❌ 错误: JSON格式不正确")
        sys.exit(1)
    
    # 启动工作流
    project_name = requirements.get("product_name", "未命名项目")
    workflow = ProductDevelopmentWorkflow(project_name)
    
    result = workflow.start_project(requirements)
    
    # 输出结果
    print("\n" + "="*60)
    print("📊 项目启动完成")
    print("="*60)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # 保存任务清单
    output_file = f"workflow_{workflow.project_id}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"\n💾 任务清单已保存: {output_file}")

if __name__ == "__main__":
    main()
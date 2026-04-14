#!/usr/bin/env python3
"""
Query-Amplifier 产品评审组 - 自动化评审脚本
用法: python audit.py SKILL.md [--output report.md] [--roles PM,UX,TECH,SEC,DATA,LEGAL]
"""

import json
import sys
import re
from datetime import datetime
from typing import Dict, List, Any

# 评审角色定义
ROLES = {
    "PM": {
        "name": "产品经理",
        "weight": 0.20,
        "checklist": [
            ("产品定位清晰度", "SKILL.md 是否清晰定义了产品定位和目标用户"),
            ("需求匹配度", "是否解决了用户真实痛点"),
            ("差异化竞争力", "与现有搜索扩展工具的差异"),
            ("可扩展性", "是否支持未来功能扩展"),
            ("商业价值", "是否有明确的商业应用场景"),
        ]
    },
    "UX": {
        "name": "用户体验",
        "weight": 0.15,
        "checklist": [
            ("交互流程合理性", "用户输入到输出的流程是否顺畅"),
            ("反馈清晰度", "输出结果是否易于理解和操作"),
            ("错误处理", "一词多义和边界情况的处理"),
            ("学习成本", "新用户是否能快速上手"),
            ("输出格式", "JSON 输出是否结构化和可操作"),
        ]
    },
    "TECH": {
        "name": "技术专家",
        "weight": 0.20,
        "checklist": [
            ("结构规范性", "SKILL.md 是否符合 Claude/Google 规范"),
            ("强制要求完整性", "双轨扩展、暗语深度等强制要求"),
            ("联网搜索强制性", "web_search 指令是否明确"),
            ("质量检验机制", "质量评分和迭代策略"),
            ("可维护性", "代码和文档是否易于维护"),
        ]
    },
    "SEC": {
        "name": "安全合规",
        "weight": 0.15,
        "checklist": [
            ("敏感词处理", "是否包含不当内容的过滤机制"),
            ("滥用防护", "是否防止被用于恶意目的"),
            ("隐私保护", "是否涉及用户隐私数据"),
            ("内容合规", "生成的内容是否符合平台规范"),
            ("安全声明", "Safety 区块是否充分"),
        ]
    },
    "DATA": {
        "name": "数据质量",
        "weight": 0.20,
        "checklist": [
            ("暗语准确性", "暗语是否真实存在且有来源"),
            ("置信度评分", "评分是否合理且有依据"),
            ("覆盖度", "是否覆盖语义/暗语/事件/角色/行为"),
            ("独立性", "暗语是否为独立词而非核心词 + 后缀"),
            ("时效性", "是否通过联网搜索获取最新用语"),
        ]
    },
    "LEGAL": {
        "name": "法务",
        "weight": 0.10,
        "checklist": [
            ("许可证合规", "LICENSE 文件是否完整"),
            ("法律风险", "生成暗语是否有法律风险"),
            ("免责声明", "是否有充分的免责条款"),
            ("版权合规", "引用来源是否有版权风险"),
            ("知识产权", "skill 名称和定义是否有 IP 冲突"),
        ]
    }
}


def read_skill_file(filepath: str) -> str:
    """读取 SKILL.md 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"错误：无法读取文件 - {e}")
        sys.exit(1)


def check_frontmatter(content: str) -> Dict[str, Any]:
    """检查 YAML frontmatter"""
    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return {"valid": False, "issues": ["缺少 YAML frontmatter"]}
    
    frontmatter = match.group(1)
    required = ["name:", "description:"]
    issues = []
    
    for field in required:
        if field not in frontmatter:
            issues.append(f"缺少必填字段: {field}")
    
    return {"valid": len(issues) == 0, "issues": issues}


def check_required_sections(content: str) -> Dict[str, Any]:
    """检查必需区块"""
    required = [
        "When to use",
        "Do NOT use",
        "Step 1",
        "Step 2",
        "Quality Validation",
        "Iteration Loop",
    ]
    
    missing = []
    for section in required:
        if section not in content:
            missing.append(section)
    
    return {"valid": len(missing) == 0, "missing": missing}


def check_web_search_mandate(content: str) -> Dict[str, Any]:
    """检查联网搜索强制要求"""
    checks = [
        ("site:reddit.com" in content, "Reddit 搜索指令"),
        ("site:x.com" in content, "X/Twitter 搜索指令"),
        ("tiktok" in content.lower(), "TikTok 搜索指令"),
        ("必须执行" in content, "必须执行标记"),
    ]
    
    failed = [name for check, name in checks if not check]
    return {"valid": len(failed) == 0, "failed": failed}


def check_safety_section(content: str) -> Dict[str, Any]:
    """检查安全区块"""
    has_safety = "## Safety" in content
    has_limitations = "不生成" in content
    has_context = "标注使用场景" in content
    
    return {
        "valid": has_safety and has_limitations,
        "issues": [] if has_safety else ["缺少 Safety 区块"],
    }


def run_role_audit(role_key: str, content: str) -> Dict[str, Any]:
    """执行单个角色的评审"""
    role = ROLES[role_key]
    score = 100
    issues = []
    
    # 通用检查
    if role_key == "TECH":
        fm = check_frontmatter(content)
        if not fm["valid"]:
            score -= 15
            issues.extend(fm["issues"])
        
        sections = check_required_sections(content)
        if not sections["valid"]:
            score -= 15
            issues.append(f"缺少区块: {sections['missing']}")
        
        ws = check_web_search_mandate(content)
        if not ws["valid"]:
            score -= 10
            issues.append(f"缺少搜索指令: {ws['failed']}")
    
    if role_key == "SEC":
        safety = check_safety_section(content)
        if not safety["valid"]:
            score -= 20
            issues.extend(safety["issues"])
    
    if role_key == "LEGAL":
        if "LICENSE" not in content and "license" not in content:
            score -= 10
            issues.append("缺少许可证声明")
    
    # 模拟各角色专业检查 (基于 5 轮测试经验)
    if role_key == "PM":
        # 产品定位检查
        if "搜索放大器" not in content:
            score -= 5
            issues.append("产品名称不清晰")
    
    if role_key == "UX":
        # 用户体验检查
        if "一词多义" not in content:
            score -= 10
            issues.append("缺少一词多义处理")
    
    if role_key == "DATA":
        # 数据质量检查
        if "暗语深度" not in content:
            score -= 15
            issues.append("缺少暗语深度检查")
        if "独立词" not in content:
            score -= 10
            issues.append("缺少独立暗语要求")
    
    return {
        "role": role["name"],
        "score": max(0, score),
        "issues": issues,
        "grade": "优秀" if score >= 90 else "良好" if score >= 75 else "合格" if score >= 60 else "不合格"
    }


def generate_report(results: List[Dict], filepath: str = None):
    """生成评审报告"""
    total_score = sum(r["score"] * ROLES[k]["weight"] for k, r in zip(results.keys(), results.values()))
    critical = sum(1 for r in results.values() if r["score"] < 60)
    high = sum(1 for r in results.values() if 60 <= r["score"] < 75)
    medium = sum(1 for r in results.values() if 75 <= r["score"] < 85)
    
    report = f"""# Query-Amplifier 产品评审报告

## 执行摘要
- **评审日期**: {datetime.now().strftime('%Y-%m-%d')}
- **评审版本**: v1.0.0
- **评审结果**: {'Pass' if total_score >= 80 else 'Conditional Pass' if total_score >= 70 else 'Fail'}
- **综合评分**: {total_score:.1f}/100
- **Critical**: {critical} | **High**: {high} | **Medium**: {medium}

## 各角色评审详情

"""
    
    for role_key, result in results.items():
        role = ROLES[role_key]
        report += f"""### {role['name']} ({role_key})
- **评分**: {result['score']}/100 ({result['grade']})
- **问题数**: {len(result['issues'])}
"""
        if result['issues']:
            report += "- " + "\n- ".join(result['issues']) + "\n"
        report += "\n"
    
    report += f"""## 综合评分
- **加权平均分**: {total_score:.1f}/100
- **最低分角色**: {min(results.items(), key=lambda x: x[1]['score'])[0]}
- **最高分角色**: {max(results.items(), key=lambda x: x[1]['score'])[0]}

## 评审结论
- **是否通过**: {'✓ 是' if total_score >= 80 else '✗ 否'}
- **发布条件**: {'所有 Critical 问题已修复' if critical > 0 else '可以直接发布'}
- **后续跟进**: {'需要修复 ' + str(critical) + ' 个 Critical 和 ' + str(high) + ' 个 High 问题' if critical + high > 0 else '无阻塞问题'}
"""
    
    if filepath:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"报告已保存至: {filepath}")
    else:
        print(report)
    
    return total_score


def main():
    if len(sys.argv) < 2:
        print("用法: python audit.py SKILL.md [--output report.md] [--roles PM,UX,TECH,SEC,DATA,LEGAL]")
        sys.exit(1)
    
    skill_file = sys.argv[1]
    output_file = None
    roles_to_run = list(ROLES.keys())
    
    # 解析参数
    for i, arg in enumerate(sys.argv):
        if arg == "--output" and i + 1 < len(sys.argv):
            output_file = sys.argv[i + 1]
        if arg == "--roles" and i + 1 < len(sys.argv):
            roles_to_run = sys.argv[i + 1].split(",")
    
    content = read_skill_file(skill_file)
    
    # 执行评审
    results = {}
    for role_key in roles_to_run:
        if role_key in ROLES:
            results[role_key] = run_role_audit(role_key, content)
    
    # 生成报告
    score = generate_report(results, output_file)
    
    # 退出码
    sys.exit(0 if score >= 80 else 1)


if __name__ == "__main__":
    main()

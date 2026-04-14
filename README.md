# Query-Amplifier

> 🔍 **搜索放大器** — 面向搜索场景的查询扩展引擎

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](./package.json)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)
[![Skill Format](https://img.shields.io/badge/skill-claude%2Fgoogle%20compatible-orange.svg)](./SKILL.md)
[![Status](https://img.shields.io/badge/status-ready-success.svg)](./SKILL.md)

---

## 产品介绍

用户输入目标词 → 系统自动生成关联词、替代说法、别称和圈层暗语 → 将单点搜索扩展为一组并行查询。

**增强搜索引擎，不替代搜索引擎。** 减少因表达差异、术语变体和隐性说法造成的漏检。

## 核心能力

| 能力 | 说明 | 竞品对比 |
|------|------|----------|
| 🔍 **查询扩展** | 将单一搜索词扩展为关联词、替代说法、别称和圈层暗语 | 优于同义词词典 |
| 🧠 **意图保留** | 在扩展过程中保持原始搜索意图不变 | 智能筛选，避免偏离 |
| ⚡ **并行查询** | 生成一组可并行执行的搜索查询 | AND/OR/排除策略 |
| 📊 **质量检验** | 8 项自动检查 + 迭代优化确保输出质量 | 行业首创 |
| 🌐 **实时联网** | 4 平台强制搜索 (UD + Reddit + X + TikTok) | 获取最新网络用语 |

## 快速开始

### 1. 直接使用

在任何支持 Agent Skill 的对话中输入：

```
帮我扩展"{目标词}"的搜索范围
```

### 2. 高级用法

```
请扩展查询: "{目标词}"
- 场景: {academic|social|technical|business|general}
- 目标圈层: [{圈层1}, {圈层2}]
- 期望数量: {数量}
- 排除词汇: [{词1}, {词2}]
```

### 3. 输出示例

```json
{
  "originalQuery": "约拍",
  "iteration": 1,
  "expandedQueries": [
    {"query": "摄影约拍", "type": "synonym", "confidence": 0.95, "confidenceBasis": "高频使用, 多平台验证", "explanation": "摄影圈核心词"},
    {"query": "私拍", "type": "jargon", "confidence": 0.90, "confidenceBasis": "搜索命中 22 条结果, 5 个权威来源", "explanation": "私下拍摄 [行为代称]", "discoveredAt": "2023-11"},
    {"query": "Coser", "type": "jargon", "confidence": 0.88, "confidenceBasis": "搜索命中 18 条结果, 4 个权威来源", "explanation": "高频关联角色 [角色关联]", "discoveredAt": "2024-01"}
  ],
  "searchCombinations": [
    {"name": "精准搜索", "queries": ["约拍", "摄影约拍", "约片"], "logic": "OR", "description": "核心词"},
    {"name": "暗语搜索", "queries": ["私拍", "私房", "互免", "寄拍"], "logic": "OR", "description": "圈内隐语"},
    {"name": "组合搜索", "queries": ["约拍 OR 约片 OR 私拍 OR 互免 OR Coser"], "logic": "OR", "description": "基础词+暗语"}
  ],
  "qualityScore": 92
}
```

## 扩展维度

| 维度 | 说明 | 示例 |
|------|------|------|
| **基础词** | 同义词、近义词、上下位词 | AI → 人工智能 → 机器学习 |
| **暗语** | 行业术语、社区暗语、流行说法 | 编程 → 写码 → 搬砖 |
| **事件** | 社会事件、地名、案件名称 | 萝莉岛、XX门 |
| **角色** | 高频关联角色、圈子、人群 | Coser、摄影师、模特 |
| **行为** | 语义相近或常被替代的行为 | 约拍 → 约炮 |

## 工作流

```
识别意图 → 联网搜索 → 基础词+暗语扩展 → 生成查询组合 → 质量检验 → 迭代优化 → 达标交付
```

详见 [WORKFLOW.md](./WORKFLOW.md)

## 质量标准

交付标准：质量评分 ≥ 80 分

| 维度 | 权重 | 说明 |
|------|------|------|
| 意图保留度 | 30% | 与原始查询的语义相似度 |
| 覆盖度 | 25% | 覆盖的维度数量 (目标≥4) |
| 独特性 | 20% | 无重复/高度相似查询 |
| 暗语深度 | 15% | 独立暗语数量 (要求≥3) |
| 准确性 | 10% | 暗语有真实来源支撑 |

## 竞品对比

详见 [COMPETITOR-ANALYSIS.md](./COMPETITOR-ANALYSIS.md)

| 维度 | **Query-Amplifier** | Google 同义词 | Thesaurus.com | ChatGPT |
|------|---------------------|---------------|---------------|---------|
| 暗语/圈层用语 | ✅ 强制挖掘 | ❌ | ❌ | ⚠️ 可选 |
| 联网实时搜索 | ✅ 4 平台强制 | ✅ 索引 | ❌ 静态 | ⚠️ Plus |
| 置信度依据 | ✅ 可追溯 | ❌ | ❌ | ❌ |
| 迭代优化 | ✅ 最多 3 次 | ❌ | ❌ | ⚠️ 手动 |
| 质量评分 | ✅ 8 项检查 | ❌ | ❌ | ❌ |

## 文档

| 文档 | 说明 |
|------|------|
| [SKILL.md](./SKILL.md) | 核心 Skill 定义 (YAML frontmatter + 指令) |
| [WORKFLOW.md](./WORKFLOW.md) | 8 阶段循环工作流详细说明 |
| [COMMUNITY-JARGON.md](./COMMUNITY-JARGON.md) | 圈层词库详细配置 |
| [examples.md](./examples.md) | 丰富的使用示例 |
| [COMPETITOR-ANALYSIS.md](./COMPETITOR-ANALYSIS.md) | 竞品对比分析 |

## 贡献

欢迎提交 Issue 和 Pull Request! 详见 [贡献指南](#)

## 许可证

[MIT License](./LICENSE) - Copyright (c) 2026 Query-Amplifier Team

---

<p align="center">
  <strong>Query-Amplifier: 让搜索更全面、更精准 🚀</strong>
</p>

# Changelog

所有重要的项目变更都会记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/)，版本遵循 [Semantic Versioning](https://semver.org/)。

## [Unreleased]

## [v1.0.0] - 2026-04-14

### Added
- 核心 Skill 定义 (符合 Claude/Google Agent Skill 开放规范)
- 基础词 + 暗语 双轨扩展机制
- 平台级强制搜索 (4 平台: Urban Dictionary + Reddit + X/Twitter + TikTok)
- 8 项质量检查 (意图保留度/覆盖度/独特性/暗语深度/准确性等)
- 迭代优化机制 (最多 3 次自动迭代)
- 置信度评分依据 (confidenceBasis: 搜索命中数 + 权威来源数)
- 暗语时效性标注 (discoveredAt: YYYY-MM 格式)
- 一词多义检测和用户确认流程
- 圈层词库配置 (COMMUNITY-JARGON.md)
- 竞品对比分析 (COMPETITOR-ANALYSIS.md)
- 产品评审组工具 (audit-team/)

### Fixed
- 5 轮迭代修复的所有问题:
  - 暗语独立性 (非"核心词 + 后缀")
  - 事件/地点维度覆盖 (如: 萝莉岛)
  - 关联角色/人群覆盖 (如: Coser)
  - 关联/替代行为覆盖 (如: 约炮)
  - 联网搜索平台覆盖 (Reddit/X/TikTok)
  - 迭代过程透明度 (iteration 字段 + 用户提示)
  - 置信度评分客观性 (搜索命中依据)
  - 术语用户友好 (双轨六维 → 基础词 + 暗语)

### Changed
- 初始版本发布

### Security
- 敏感词过滤机制 (Safety 区块)
- 滥用防护 (意图检测)
- 法律风险标注 (高风险暗语标记)

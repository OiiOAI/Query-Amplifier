# 贡献指南

感谢你对 Query-Amplifier 的关注！欢迎提交 Issue 和 Pull Request。

## 提交 Issue

### Bug 报告

请包含以下信息：

1. **问题描述**: 清晰描述你遇到的问题
2. **复现步骤**: 如何触发这个问题
3. **期望行为**: 你期望的正确行为
4. **实际行为**: 当前的实际行为
5. **环境信息**: 操作系统、Agent 版本等
6. **截图/日志**: 如有可能，提供截图或日志

### 功能建议

请包含以下信息：

1. **功能描述**: 你想要添加的功能
2. **使用场景**: 这个功能在什么场景下有用
3. **替代方案**: 你考虑过的替代方案
4. **额外信息**: 任何其他相关信息

## 提交 Pull Request

### 开发流程

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交你的改动 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 提交消息格式

我们使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式：

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

**Type 可选值**:
- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具相关

**示例**:
```
feat(skill): add platform-level forced search
fix(data): improve confidence scoring accuracy
docs(readme): update quick start guide
```

### PR 检查清单

提交 PR 前，请确认：

- [ ] 代码遵循本项目的代码风格
- [ ] 已添加必要的测试
- [ ] 已更新相关文档
- [ ] 提交消息符合 Conventional Commits 格式
- [ ] PR 描述清晰，包含变更说明

## 代码审查

所有 PR 都需要经过至少一位维护者的审查。审查标准：

1. **功能正确性**: 代码是否按预期工作
2. **代码质量**: 代码是否清晰、可维护
3. **测试覆盖**: 是否有足够的测试
4. **文档完整**: 是否更新了相关文档

## 行为准则

请保持友善和尊重。我们欢迎所有建设性的讨论和建议。

## 许可证

通过提交 PR，你同意你的贡献将在 MIT License 下发布。

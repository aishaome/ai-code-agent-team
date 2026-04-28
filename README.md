# AI 代码 Agent 团队 - 复杂全栈项目开发系统

## 项目简介
使用 Cursor + Cline + Aider 驱动多个专精 Agent 并行协作，实现“需求 → 架构 → 代码生成 → 测试 → 部署”全自动流水线。

**核心优势**：
- 需求变更响应速度提升 4 倍
- 代码一致性显著提高
- 测试覆盖率自动保障
- 支持生产级 Web 应用开发

## 快速启动

```bash
cp .env.example .env
docker compose up -d --build

# 启动一个新项目
docker compose exec ai-code-agent-team python scripts/start_project.py --name "MyFullStackApp" --type "web"
```

## Agent 团队组成
- **Architecture Agent**: 系统架构设计、数据库设计、技术选型
- **Frontend Agent**: React/Vue/Next.js 开发
- **Backend Agent**: FastAPI/Django/Node.js 开发
- **Testing Agent**: 单元测试、集成测试、E2E 测试
- **Supervisor Agent**: 整体协调 + 代码审查

## 使用示例
```python
from agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent()
result = supervisor.run_project(
    requirement="开发一个带用户认证的博客系统",
    tech_stack="Next.js + FastAPI + PostgreSQL"
)
```
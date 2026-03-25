# CodeGuard AI

> AI 驱动的代码安全扫描器 - 检测漏洞并提供 AI 修复建议

[English](./README.md)

## 概述

CodeGuard AI 是一个智能代码安全扫描平台，检测代码库中的漏洞并提供 AI 驱动的修复建议。支持多种编程语言，可无缝集成到 CI/CD 流水线。

## 功能特性

- **多语言支持** - Python、JavaScript、TypeScript、Java、Go
- **安全规则引擎** - 50+ 内置安全规则
- **AI 修复建议** - LLM 驱动的自动修复推荐
- **多种报告格式** - HTML、SARIF、JSON 输出
- **Python SDK** - 编程方式访问扫描引擎
- **CLI 工具** - 命令行本地扫描
- **GitHub 集成** - CI/CD 流水线集成

## 快速开始

### 安装

```bash
# 使用 pip
pip install codeguard-ai

# 使用 SDK
pip install codeguard-sdk

# 或从源码安装
git clone https://github.com/Ming-H/codeguard-ai.git
cd codeguard-ai/backend
pip install -e ".[dev]"
```

### CLI 使用

```bash
# 登录
codeguard login --api-key YOUR_API_KEY

# 扫描项目
codeguard scan ./my-project

# 使用特定规则扫描
codeguard scan ./my-project --rules sql-injection,xss

# 输出 SARIF 格式
codeguard scan ./my-project --format sarif --output results.sarif

# 列出可用规则
codeguard rules --language python
```

### Python SDK

```python
from codeguard import CodeGuardClient

# 初始化客户端
client = CodeGuardClient(api_key="your-api-key")

# 扫描代码
result = client.scan(
    code="query = f'SELECT * FROM users WHERE id = {user_id}'",
    language="python"
)

# 获取漏洞
for vuln in result.vulnerabilities:
    print(f"{vuln.rule_id}: {vuln.message}")
    print(f"  修复: {vuln.fix_suggestion}")
```

## 架构

```
┌─────────────────────────────────────────────────────────────┐
│                        前端                                  │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   仪表盘    │  │    项目     │  │      报告           │  │
│  │             │  │             │  │                     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      API 网关                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    认证     │  │    速率     │  │      路由           │  │
│  │             │  │    限制     │  │                     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      扫描引擎                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    AST      │  │    规则     │  │      AI 修复        │  │
│  │   解析器    │  │    引擎     │  │      服务           │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## 安全规则

### 支持的分类

| 分类 | 规则数 | 语言 |
|------|--------|------|
| 注入 | SQL 注入、命令注入、LDAP 注入 | 全部 |
| 认证 | 硬编码凭据、弱密码 | 全部 |
| XSS | 反射型 XSS、存储型 XSS、DOM XSS | JS, TS, Python |
| 加密 | 弱加密、硬编码密钥 | 全部 |
| 路径遍历 | 目录遍历 | Python, Java |
| SSRF | 服务端请求伪造 | Python, JS |

### 示例规则

```yaml
# SQL 注入检测
id: sql-injection
severity: critical
languages: [python, javascript, java, go]
patterns:
  - "f\"SELECT.*{.*}\""
  - "f'SELECT.*{.*}'"
  - "+ SELECT"
message: "潜在的 SQL 注入漏洞"
fix: "使用参数化查询替代字符串拼接"
```

## API 端点

| 端点 | 方法 | 描述 |
|------|------|------|
| `/api/v1/scan` | POST | 扫描代码漏洞 |
| `/api/v1/projects` | GET | 列出项目 |
| `/api/v1/projects/{id}` | GET | 获取项目详情 |
| `/api/v1/scans/{id}` | GET | 获取扫描结果 |
| `/api/v1/rules` | GET | 列出安全规则 |
| `/api/v1/reports/{id}` | GET | 下载报告 |

## 报告格式

### HTML 报告
交互式仪表盘包含：
- 漏洞摘要
- 详细发现
- 代码片段
- 修复建议

### SARIF 报告
CI/CD 集成标准格式：
- GitHub Advanced Security
- Azure DevOps
- GitLab

### JSON 报告
机器可读格式，用于：
- 自定义集成
- 自动化工作流
- API 消费者

## Docker 部署

```bash
# 使用 Docker Compose
docker-compose up -d

# 访问地址 http://localhost:3000
```

## 项目结构

```
codeguard-ai/
├── backend/
│   ├── api-gateway/      # API 网关服务
│   ├── scan-engine/      # 核心扫描引擎
│   │   ├── rules/        # 安全规则
│   │   ├── parsers/      # 语言解析器
│   │   └── analyzers/    # 代码分析器
│   ├── ai-service/       # AI 修复建议
│   └── report-generator/ # 报告生成
├── frontend/             # React 仪表盘
├── sdk/                  # Python SDK
├── cli/                  # CLI 工具
├── infra/                # 基础设施配置
└── scripts/              # 工具脚本
```

## 许可证

MIT License

## 贡献

欢迎贡献代码！提交 PR 前请阅读贡献指南。

# CodeGuard AI - AI 代码安全审计平台

> **项目规划文档 v1.0**
>
> 创建日期: 2026-03-25
>
> 状态: 规划中

---

## 目录

1. [项目概述](#1-项目概述)
2. [核心功能清单](#2-核心功能清单)
3. [技术架构](#3-技术架构)
4. [API 设计](#4-api-设计)
5. [开发计划](#5-开发计划)
6. [成功指标](#6-成功指标)

---

## 1. 项目概述

### 1.1 项目名称

**CodeGuard AI** - AI 代码安全审计平台

### 1.2 一句话描述

基于大语言模型的智能代码安全审计平台，为企业和开发者提供实时、精准的代码漏洞检测、AI 攻击防护和安全合规检查服务。

### 1.3 目标用户

| 用户群体 | 痛点需求 | 付费意愿 |
|---------|---------|---------|
| **企业开发团队** | 代码库安全审计、合规性检查、DevSecOps 集成 | 高 (年费订阅) |
| **独立开发者** | 个人项目安全扫描、漏洞修复建议 | 中 (按次付费) |
| **安全团队** | AI 攻击检测、威胁情报、安全报告生成 | 高 (企业版) |
| **CI/CD 平台** | 自动化安全门禁、流水线集成 | 中 (API 调用) |

### 1.4 市场背景

- **51%** 开发者最关心代码安全问题
- **93%** 安全专家预计每天将面临 AI 生成攻击
- **企业安全预算** 持续增长，安全工具付费意愿强烈
- **AI 代码助手普及** 带来新的安全风险（恶意代码注入、供应链攻击）

### 1.5 核心价值主张

```
+------------------+     +------------------+     +------------------+
|   传统 SAST      |     |   CodeGuard AI   |     |   竞品优势       |
+------------------+     +------------------+     +------------------+
| 规则驱动         | --> | AI + 规则混合    | --> | 更高检出率       |
| 误报率高 (30%+)  |     | 智能降噪 (5%以下)|     | 更少干扰         |
| 无上下文理解     |     | 语义级分析       |     | 更精准修复建议   |
| 无 AI 攻击防护   |     | AI 攻击检测引擎  |     | 独特能力         |
| 周级更新规则     |     | 实时学习新威胁   |     | 更快响应         |
+------------------+     +------------------+     +------------------+
```

---

## 2. 核心功能清单

### 2.1 功能优先级矩阵

```
           高价值
              ^
              |
    P0        |        P1
 [核心 MVP]   |    [差异化功能]
              |
<-------------+--------------> 高复杂度
              |
    P2        |        P3
 [增强体验]   |    [未来规划]
              |
           低价值
```

---

### 2.2 P0 - 核心功能 (MVP 必备)

#### F001 - 代码安全扫描引擎

**描述**: 支持主流编程语言的静态代码分析，检测 OWASP Top 10 和 CWE 常见漏洞。

**详细规格**:

| 维度 | 规格 |
|-----|-----|
| 支持语言 | Python, JavaScript/TypeScript, Java, Go, Rust (MVP); C/C++, PHP, Ruby (P1) |
| 漏洞类型 | SQL注入、XSS、CSRF、命令注入、路径遍历、SSRF、XXE、反序列化、硬编码密钥 |
| 扫描方式 | 文件上传、Git 仓库接入、API 调用、CLI 工具 |
| 输出格式 | JSON、SARIF、HTML 报告、IDE 集成 |

**用户故事**:
```
作为 开发者
我希望 上传代码或连接 Git 仓库进行安全扫描
以便于 在代码合并前发现并修复安全漏洞
```

**验收标准**:
- [ ] 支持 Python/JS/Java/Go 四种语言
- [ ] 检测至少 20 种漏洞类型
- [ ] 单文件扫描响应时间 < 5s
- [ ] 误报率 < 15%

---

#### F002 - AI 漏洞分析与修复建议

**描述**: 利用 LLM 对检测到的漏洞进行深度分析，生成上下文相关的修复代码建议。

**详细规格**:

| 维度 | 规格 |
|-----|-----|
| 分析深度 | 漏洞原理、影响范围、攻击路径、修复方案 |
| 修复建议 | 自动生成修复代码 diff、多种修复方案对比 |
| 交互方式 | 问答式深入分析、代码上下文关联 |
| LLM 支持 | GPT-4、Claude 3、开源模型 (可配置) |

**用户故事**:
```
作为 开发者
我希望 获得漏洞的详细解释和可直接应用的修复代码
以便于 快速理解并修复问题，而不是仅仅看到告警
```

**验收标准**:
- [ ] 每个漏洞提供至少 2 种修复方案
- [ ] 修复代码可直接应用 (无需大量修改)
- [ ] 支持中英文分析报告

---

#### F003 - 用户认证与项目管理

**描述**: 多租户架构下的用户管理、团队协作和项目组织。

**详细规格**:

| 维度 | 规格 |
|-----|-----|
| 认证方式 | 邮箱注册、GitHub OAuth、SSO (企业版) |
| 组织结构 | 个人空间 → 团队 → 企业 |
| 权限模型 | Owner / Admin / Developer / Viewer |
| 配额管理 | 免费额度、订阅套餐、企业定制 |

**验收标准**:
- [ ] 支持 GitHub OAuth 登录
- [ ] 团队邀请和权限管理
- [ ] 项目级扫描历史记录

---

#### F004 - Web 控制台

**描述**: 用户进行代码扫描、查看报告、管理项目的 Web 界面。

**详细规格**:

| 页面 | 功能 |
|-----|-----|
| 仪表盘 | 扫描概览、漏洞趋势、安全评分 |
| 项目管理 | 代码源配置、扫描历史、分支管理 |
| 扫描结果 | 漏洞列表、严重性分级、代码定位 |
| 修复中心 | AI 分析、修复建议、一键应用 |
| 报告导出 | PDF/HTML 报告、合规报告 |

---

### 2.3 P1 - 差异化功能

#### F005 - AI 攻击检测引擎

**描述**: 专门检测 AI 生成代码中的恶意行为、后门和供应链攻击。

**检测能力**:

```
+---------------------------+
|     AI 攻击检测矩阵       |
+---------------------------+
| • 恶意代码注入            |  <- AI 助手被诱导生成恶意代码
| • 数据外泄通道            |  <- 隐蔽数据传输
| • 依赖投毒检测            |  <- 恶意 npm/pypi 包
| • 后门与逻辑炸弹          |  <- 时间/条件触发
| • Prompt 注入残留         |  <- AI 提示词攻击痕迹
| • 代码混淆与加壳          |  <- 隐藏恶意行为
+---------------------------+
```

**技术方案**:
- 静态分析 + LLM 语义理解
- 已知恶意模式库 + 异常行为检测
- 依赖包信誉系统

---

#### F006 - Git 集成与 CI/CD 流水线

**描述**: 与主流代码平台和 CI 系统深度集成，实现自动化安全门禁。

**集成目标**:

| 平台类型 | 支持列表 |
|---------|---------|
| 代码托管 | GitHub, GitLab, Bitbucket, Gitee |
| CI/CD | GitHub Actions, GitLab CI, Jenkins, CircleCI |
| IDE | VS Code, JetBrains, Vim/Neovim |

**CI/CD 集成示例**:

```yaml
# .github/workflows/codeguard.yml
name: CodeGuard Security Scan
on: [push, pull_request]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: CodeGuard Scan
        uses: codeguard/action@v1
        with:
          api-key: ${{ secrets.CODEGUARD_API_KEY }}
          fail-on: critical  # critical/high/medium/low/none

      - name: Upload SARIF
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: codeguard.sarif
```

---

#### F007 - 安全报告与合规检查

**描述**: 生成符合行业标准的安全报告，支持合规性检查。

**支持的合规框架**:

- **OWASP Top 10** (2021)
- **CWE Top 25** Most Dangerous Software Weaknesses
- **PCI DSS** 支付卡行业数据安全标准
- **SOC 2** 服务组织控制报告
- **GDPR** 数据保护合规
- **HIPAA** 医疗数据安全 (P2)

---

#### F008 - API 开放平台

**描述**: 提供 RESTful API 和 SDK，支持第三方系统集成。

**API 能力**:
- 项目管理 API
- 扫描触发与结果获取
- Webhook 事件通知
- 批量扫描 API

**SDK 支持**:
- Python SDK
- JavaScript/TypeScript SDK
- Go SDK

---

### 2.4 P2 - 增强功能

#### F009 - 自定义规则引擎

**描述**: 允许用户创建企业特定的安全规则和扫描策略。

**功能**:
- 可视化规则编辑器
- 规则模板库
- 规则测试沙盒
- 规则共享市场

---

#### F010 - 安全知识库与培训

**描述**: 基于扫描结果生成个性化安全培训内容。

**功能**:
- 漏洞知识卡片
- 交互式安全挑战
- 团队安全评分榜
- 培训进度追踪

---

#### F011 - 实时协作与评审

**描述**: 团队成员对扫描结果进行协作评审和修复跟踪。

**功能**:
- 漏洞指派与状态跟踪
- 修复评审流程
- 讨论与注释
- Slack/钉钉/飞书通知

---

#### F012 - 私有化部署

**描述**: 支持企业私有云和本地部署。

**部署形态**:
- Docker Compose (单机)
- Kubernetes (集群)
- Helm Charts
- 离线环境支持

---

### 2.5 功能路线图

```
2026 Q2 (MVP)          2026 Q3               2026 Q4               2027 Q1
    |                     |                     |                     |
    v                     v                     v                     v
+----------+         +----------+         +----------+         +----------+
| F001     |         | F005     |         | F009     |         | F012     |
| F002     | ------> | F006     | ------> | F010     | ------> | 企业版   |
| F003     |         | F007     |         | F011     |         | 增强功能 |
| F004     |         | F008     |         |          |         |          |
+----------+         +----------+         +----------+         +----------+
    |                     |                     |                     |
  P0 MVP               P1 差异化             P2 增强              P3 扩展
```

---

## 3. 技术架构

### 3.1 系统架构图

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CodeGuard AI Platform                          │
└─────────────────────────────────────────────────────────────────────────────┘

                                  ┌──────────────┐
                                  │   用户接入   │
                                  └──────┬───────┘
                                         │
        ┌────────────────────────────────┼────────────────────────────────┐
        │                                │                                │
        ▼                                ▼                                ▼
┌───────────────┐              ┌───────────────┐              ┌───────────────┐
│  Web Console  │              │   CLI Tool    │              │   API/SDK     │
│   (React)     │              │    (Go)       │              │  (REST/GraphQL)│
└───────┬───────┘              └───────┬───────┘              └───────┬───────┘
        │                              │                              │
        └──────────────────────────────┼──────────────────────────────┘
                                       │
                              ┌────────▼────────┐
                              │   API Gateway   │
                              │   (Kong/APISIX) │
                              │                 │
                              │ • 限流/熔断     │
                              │ • 认证/授权     │
                              │ • 日志/监控     │
                              └────────┬────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌───────────────┐            ┌───────────────┐
│  用户服务     │            │  项目服务     │            │  计费服务     │
│  (user-svc)   │            │  (project-svc)│            │ (billing-svc) │
│               │            │               │            │               │
│ • 认证授权    │            │ • 项目管理    │            │ • 用量统计    │
│ • 组织管理    │            │ • 代码源集成  │            │ • 订阅管理    │
│ • 权限控制    │            │ • 扫描历史    │            │ • 发票管理    │
└───────────────┘            └───────────────┘            └───────────────┘
                                       │
                                       │
                              ┌────────▼────────┐
                              │   扫描引擎      │
                              │  (scan-engine)  │
                              │                 │
                              │ ┌─────────────┐ │
                              │ │ SAST Core   │ │
                              │ │ (Semgrep/   │ │
                              │ │  CodeQL)    │ │
                              │ └──────┬──────┘ │
                              │        │        │
                              │ ┌──────▼──────┐ │
                              │ │ AI Analyzer │ │
                              │ │ (LLM + RAG) │ │
                              │ └──────┬──────┘ │
                              │        │        │
                              │ ┌──────▼──────┐ │
                              │ │ AI Attack   │ │
                              │ │ Detector    │ │
                              │ └─────────────┘ │
                              └────────┬────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌───────────────┐            ┌───────────────┐
│  消息队列     │            │   缓存层      │            │   数据层      │
│  (Redis       │            │  (Redis       │            │               │
│   Streams)    │            │   Cluster)    │            │ ┌───────────┐ │
│               │            │               │            │ │PostgreSQL │ │
│ • 扫描任务    │            │ • 会话缓存    │            │ │ (主数据库)│ │
│ • 通知事件    │            │ • 结果缓存    │            │ └───────────┘ │
│ • 日志流      │            │ • 限流计数    │            │ ┌───────────┐ │
└───────────────┘            └───────────────┘            │ │  MinIO    │ │
                                                          │ │(代码存储) │ │
                                                          │ └───────────┘ │
                                                          │ ┌───────────┐ │
                                                          │ │ClickHouse │ │
                                                          │ │(分析数据) │ │
                                                          │ └───────────┘ │
                                                          └───────────────┘

                              ┌─────────────────┐
                              │   外部服务      │
                              │                 │
                              │ • GitHub API    │
                              │ • GitLab API    │
                              │ • LLM APIs      │
                              │ • 支付网关      │
                              │ • 邮件/短信     │
                              └─────────────────┘
```

### 3.2 技术栈选择

#### 3.2.1 前端技术栈

| 技术 | 版本 | 选择理由 |
|-----|-----|---------|
| **React** | 18.x | 生态成熟、团队熟悉、组件丰富 |
| **TypeScript** | 5.x | 类型安全、开发体验好 |
| **Next.js** | 14.x | SSR/SSG、路由、API routes |
| **Tailwind CSS** | 3.x | 快速开发、一致性设计 |
| **Monaco Editor** | 最新 | 代码展示、diff 高亮 |
| **React Query** | 5.x | 数据获取、缓存、状态管理 |
| **Zustand** | 4.x | 轻量级全局状态管理 |

#### 3.2.2 后端技术栈

| 技术 | 版本 | 选择理由 |
|-----|-----|---------|
| **Python** | 3.11+ | AI/ML 生态、快速开发 |
| **FastAPI** | 0.100+ | 高性能、自动文档、类型提示 |
| **Go** | 1.21+ | 高并发、CLI 工具、性能敏感模块 |
| **PostgreSQL** | 15+ | 可靠性、JSON 支持、扩展性 |
| **Redis** | 7.x | 缓存、会话、消息队列 |
| **ClickHouse** | 最新 | 分析查询、时序数据、聚合统计 |

#### 3.2.3 AI/ML 技术栈

| 技术 | 用途 | 选择理由 |
|-----|-----|---------|
| **OpenAI API** | 主力 LLM | 能力最强、稳定可靠 |
| **Claude API** | 备选 LLM | 长文本、代码理解强 |
| **LangChain** | LLM 编排 | 工具调用、链式处理 |
| **Semgrep** | 静态分析 | 开源、规则丰富、可扩展 |
| **CodeQL** | 深度分析 | 语义级分析、数据流追踪 |

#### 3.2.4 基础设施

| 技术 | 用途 | 选择理由 |
|-----|-----|---------|
| **Docker** | 容器化 | 标准化部署 |
| **Kubernetes** | 容器编排 | 弹性伸缩、高可用 |
| **Terraform** | IaC | 云资源管理 |
| **GitHub Actions** | CI/CD | 与代码托管集成 |
| **Prometheus** | 监控 | 指标采集 |
| **Grafana** | 可视化 | 监控面板 |
| **ELK Stack** | 日志 | 集中式日志管理 |

#### 3.2.5 云服务选型

| 服务 | 选型 | 备选 |
|-----|-----|-----|
| **主云平台** | 阿里云 | AWS、腾讯云 |
| **CDN** | 阿里云 CDN | CloudFront |
| **对象存储** | OSS | S3 |
| **容器服务** | ACK | EKS |
| **数据库** | RDS PostgreSQL | 自建 |
| **缓存** | Redis 云版 | 自建 |

---

### 3.3 项目目录结构

```
codeguard-ai/
├── .github/
│   ├── workflows/              # GitHub Actions
│   │   ├── ci.yml
│   │   ├── cd.yml
│   │   └── security-scan.yml
│   └── ISSUE_TEMPLATE/
│
├── docs/                       # 文档
│   ├── architecture/           # 架构设计
│   ├── api/                    # API 文档
│   ├── deployment/             # 部署指南
│   └── development/            # 开发指南
│
├── frontend/                   # 前端应用
│   ├── src/
│   │   ├── app/               # Next.js App Router
│   │   ├── components/        # React 组件
│   │   │   ├── common/        # 通用组件
│   │   │   ├── scan/          # 扫描相关
│   │   │   ├── report/        # 报告相关
│   │   │   └── dashboard/     # 仪表盘
│   │   ├── hooks/             # 自定义 Hooks
│   │   ├── lib/               # 工具库
│   │   ├── services/          # API 服务
│   │   ├── stores/            # 状态管理
│   │   └── types/             # TypeScript 类型
│   ├── public/
│   ├── tests/
│   ├── next.config.js
│   ├── tailwind.config.js
│   └── package.json
│
├── backend/                    # 后端服务
│   ├── services/
│   │   ├── user-service/      # 用户服务
│   │   │   ├── app/
│   │   │   │   ├── api/       # API 路由
│   │   │   │   ├── models/    # 数据模型
│   │   │   │   ├── schemas/   # Pydantic 模型
│   │   │   │   ├── services/  # 业务逻辑
│   │   │   │   └── main.py
│   │   │   ├── tests/
│   │   │   ├── Dockerfile
│   │   │   └── pyproject.toml
│   │   │
│   │   ├── project-service/   # 项目服务
│   │   ├── scan-service/      # 扫描服务
│   │   ├── billing-service/   # 计费服务
│   │   └── notification-service/
│   │
│   ├── scan-engine/           # 扫描引擎核心
│   │   ├── analyzers/
│   │   │   ├── sast/          # 静态分析
│   │   │   ├── ai/            # AI 分析
│   │   │   └── attack/        # AI 攻击检测
│   │   ├── rules/             # 规则库
│   │   ├── parsers/           # 代码解析器
│   │   └── core/
│   │
│   ├── libs/                  # 共享库
│   │   ├── common/            # 通用工具
│   │   ├── auth/              # 认证模块
│   │   ├── database/          # 数据库工具
│   │   └── ai/                # AI 工具
│   │
│   └── gateway/               # API 网关配置
│
├── cli/                        # CLI 工具
│   ├── cmd/
│   ├── internal/
│   ├── pkg/
│   ├── main.go
│   └── Makefile
│
├── sdk/                        # SDK
│   ├── python/
│   │   ├── codeguard/
│   │   ├── tests/
│   │   └── pyproject.toml
│   ├── javascript/
│   │   ├── src/
│   │   ├── tests/
│   │   └── package.json
│   └── go/
│
├── infra/                      # 基础设施
│   ├── terraform/             # Terraform 配置
│   │   ├── modules/
│   │   └── environments/
│   ├── kubernetes/            # K8s 配置
│   │   ├── base/
│   │   └── overlays/
│   └── docker/                # Docker 配置
│       ├── docker-compose.yml
│       └── docker-compose.prod.yml
│
├── scripts/                    # 脚本
│   ├── setup.sh
│   ├── deploy.sh
│   └── seed-data.py
│
├── .gitignore
├── .pre-commit-config.yaml
├── Makefile
├── docker-compose.yml
├── LICENSE
└── README.md
```

---

## 4. API 设计

### 4.1 API 设计原则

- **RESTful 风格**: 资源导向、HTTP 方法语义化
- **版本控制**: URL 路径版本 (v1, v2)
- **统一响应格式**: 成功/失败格式一致
- **分页/过滤**: 标准化查询参数
- **错误处理**: 详细错误码和消息

### 4.2 统一响应格式

#### 成功响应

```json
{
  "success": true,
  "data": {
    // 实际数据
  },
  "meta": {
    "timestamp": "2026-03-25T10:30:00Z",
    "request_id": "req_abc123"
  }
}
```

#### 分页响应

```json
{
  "success": true,
  "data": {
    "items": [],
    "pagination": {
      "page": 1,
      "page_size": 20,
      "total": 150,
      "total_pages": 8
    }
  }
}
```

#### 错误响应

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  },
  "meta": {
    "timestamp": "2026-03-25T10:30:00Z",
    "request_id": "req_abc123"
  }
}
```

---

### 4.3 核心 API 端点

#### 4.3.1 认证 API

```
POST   /api/v1/auth/register          # 用户注册
POST   /api/v1/auth/login             # 用户登录
POST   /api/v1/auth/logout            # 用户登出
POST   /api/v1/auth/refresh           # 刷新 Token
POST   /api/v1/auth/password/reset    # 重置密码
GET    /api/v1/auth/oauth/github      # GitHub OAuth
GET    /api/v1/auth/oauth/github/callback
```

#### 4.3.2 用户与组织 API

```
GET    /api/v1/users/me               # 获取当前用户信息
PUT    /api/v1/users/me               # 更新用户信息

GET    /api/v1/organizations          # 获取组织列表
POST   /api/v1/organizations          # 创建组织
GET    /api/v1/organizations/{org_id} # 获取组织详情
PUT    /api/v1/organizations/{org_id} # 更新组织
DELETE /api/v1/organizations/{org_id} # 删除组织

GET    /api/v1/organizations/{org_id}/members
POST   /api/v1/organizations/{org_id}/members
DELETE /api/v1/organizations/{org_id}/members/{user_id}
PUT    /api/v1/organizations/{org_id}/members/{user_id}/role
```

#### 4.3.3 项目 API

```
GET    /api/v1/projects                        # 获取项目列表
POST   /api/v1/projects                        # 创建项目
GET    /api/v1/projects/{project_id}           # 获取项目详情
PUT    /api/v1/projects/{project_id}           # 更新项目
DELETE /api/v1/projects/{project_id}           # 删除项目

# 代码源配置
POST   /api/v1/projects/{project_id}/repository         # 关联代码仓库
GET    /api/v1/projects/{project_id}/repository         # 获取仓库信息
DELETE /api/v1/projects/{project_id}/repository         # 解除关联

# 分支管理
GET    /api/v1/projects/{project_id}/branches           # 获取分支列表
```

#### 4.3.4 扫描 API

```
# 触发扫描
POST   /api/v1/scans                           # 创建扫描任务
GET    /api/v1/scans/{scan_id}                 # 获取扫描详情
DELETE /api/v1/scans/{scan_id}                 # 取消扫描

# 扫描结果
GET    /api/v1/scans/{scan_id}/results         # 获取扫描结果列表
GET    /api/v1/scans/{scan_id}/results/{result_id}  # 获取单个结果
GET    /api/v1/scans/{scan_id}/summary         # 获取扫描摘要

# 漏洞详情
GET    /api/v1/vulnerabilities/{vuln_id}       # 获取漏洞详情
POST   /api/v1/vulnerabilities/{vuln_id}/analyze    # AI 深度分析
GET    /api/v1/vulnerabilities/{vuln_id}/fixes      # 获取修复建议

# 漏洞状态管理
PUT    /api/v1/vulnerabilities/{vuln_id}/status     # 更新状态
POST   /api/v1/vulnerabilities/{vuln_id}/comments   # 添加评论

# 项目扫描历史
GET    /api/v1/projects/{project_id}/scans     # 获取扫描历史
```

#### 4.3.5 报告 API

```
POST   /api/v1/reports                         # 生成报告
GET    /api/v1/reports/{report_id}             # 获取报告
GET    /api/v1/reports/{report_id}/download    # 下载报告 (PDF/HTML/SARIF)
GET    /api/v1/projects/{project_id}/reports   # 项目报告列表
```

#### 4.3.6 规则 API

```
GET    /api/v1/rules                           # 获取规则列表
GET    /api/v1/rules/{rule_id}                 # 获取规则详情

# 自定义规则 (P2)
POST   /api/v1/organizations/{org_id}/rules    # 创建自定义规则
GET    /api/v1/organizations/{org_id}/rules    # 获取自定义规则
PUT    /api/v1/organizations/{org_id}/rules/{rule_id}
DELETE /api/v1/organizations/{org_id}/rules/{rule_id}
```

#### 4.3.7 Webhook API

```
POST   /api/v1/webhooks                        # 创建 Webhook
GET    /api/v1/webhooks                        # 获取 Webhook 列表
DELETE /api/v1/webhooks/{webhook_id}           # 删除 Webhook
POST   /api/v1/webhooks/{webhook_id}/test      # 测试 Webhook
```

#### 4.3.8 计费 API

```
GET    /api/v1/billing/usage                   # 获取用量统计
GET    /api/v1/billing/plans                   # 获取套餐列表
POST   /api/v1/billing/subscribe               # 订阅套餐
GET    /api/v1/billing/subscription            # 获取当前订阅
PUT    /api/v1/billing/subscription            # 更新订阅
DELETE /api/v1/billing/subscription            # 取消订阅

GET    /api/v1/billing/invoices                # 获取发票列表
GET    /api/v1/billing/invoices/{invoice_id}   # 获取发票详情
```

---

### 4.4 核心数据模型

#### 4.4.1 ER 图

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    User     │       │Organization │       │   Project   │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id          │──┐    │ id          │──┐    │ id          │
│ email       │  │    │ name        │  │    │ name        │
│ password    │  │    │ plan        │  │    │ org_id      │◄──┘
│ created_at  │  │    │ created_at  │  │    │ repo_url    │
└─────────────┘  │    └─────────────┘  │    │ language    │
                 │                     │    │ created_at  │
                 │    ┌─────────────┐  │    └──────┬──────┘
                 │    │ OrgMember   │  │           │
                 │    ├─────────────┤  │           │
                 └───►│ user_id     │◄─┘           │
                      │ org_id      │              │
                      │ role        │              │
                      └─────────────┘              │
                                                   │
                      ┌─────────────┐              │
                      │    Scan     │              │
                      ├─────────────┤              │
                      │ id          │◄─────────────┘
                      │ project_id  │
                      │ status      │       ┌─────────────┐
                      │ branch      │       │Vulnerability│
                      │ commit      │       ├─────────────┤
                      │ started_at  │       │ id          │
                      │ finished_at │       │ scan_id     │◄──┐
                      └──────┬──────┘       │ rule_id     │  │
                             │              │ file        │  │
                             │              │ line        │  │
                             │              │ severity    │  │
                             │              │ status      │  │
                             │              │ cwe_id      │  │
                             │              └─────────────┘  │
                             │                               │
                             └───────────────────────────────┘

┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    Rule     │       │   Report    │       │  Webhook    │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id          │       │ id          │       │ id          │
│ name        │       │ scan_id     │       │ org_id      │
│ description │       │ type        │       │ url         │
│ severity    │       │ format      │       │ events      │
│ cwe_id      │       │ status      │       │ secret      │
│ language    │       │ created_at  │       │ created_at  │
│ pattern     │       └─────────────┘       └─────────────┘
│ org_id (nullable)
└─────────────┘
```

#### 4.4.2 主要数据模型定义

##### User (用户)

```python
class User(BaseModel):
    id: UUID
    email: str
    name: str
    avatar_url: str | None
    is_active: bool = True
    is_verified: bool = False
    created_at: datetime
    updated_at: datetime

    # OAuth 信息
    github_id: str | None
    github_username: str | None
```

##### Organization (组织)

```python
class Organization(BaseModel):
    id: UUID
    name: str
    slug: str  # URL 友好的标识
    plan: PlanType  # free/pro/enterprise
    seats: int  # 团队成员数量
    scan_quota: int  # 扫描配额
    created_at: datetime

class OrgMember(BaseModel):
    user_id: UUID
    org_id: UUID
    role: RoleType  # owner/admin/developer/viewer
    joined_at: datetime
```

##### Project (项目)

```python
class Project(BaseModel):
    id: UUID
    org_id: UUID
    name: str
    description: str | None

    # 代码源
    repository: RepositoryInfo | None

    # 配置
    default_branch: str = "main"
    languages: list[str]
    excluded_paths: list[str]  # 排除扫描的路径

    # 统计
    total_scans: int = 0
    open_vulnerabilities: int = 0
    security_score: float = 100.0

    created_at: datetime
    updated_at: datetime

class RepositoryInfo(BaseModel):
    provider: str  # github/gitlab/bitbucket
    url: str
    full_name: str  # owner/repo
    is_connected: bool
    webhook_id: str | None
```

##### Scan (扫描)

```python
class Scan(BaseModel):
    id: UUID
    project_id: UUID

    # 扫描配置
    type: ScanType  # full/incremental/diff
    branch: str
    commit_sha: str
    base_commit: str | None  # 用于 diff 扫描

    # 状态
    status: ScanStatus  # pending/running/completed/failed/cancelled
    progress: float  # 0.0 - 1.0

    # 结果摘要
    total_files: int = 0
    scanned_files: int = 0
    total_vulnerabilities: int = 0
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0

    # 时间
    started_at: datetime | None
    finished_at: datetime | None
    duration_seconds: int | None

    created_at: datetime

class ScanType(Enum):
    FULL = "full"              # 全量扫描
    INCREMENTAL = "incremental"  # 增量扫描
    DIFF = "diff"              # 差异扫描 (PR/MR)
```

##### Vulnerability (漏洞)

```python
class Vulnerability(BaseModel):
    id: UUID
    scan_id: UUID
    rule_id: str

    # 基本信息
    title: str
    description: str
    severity: Severity
    confidence: float  # 0.0 - 1.0

    # 位置
    file_path: str
    start_line: int
    end_line: int
    column: int | None

    # 代码片段
    snippet: str
    context_before: list[str]
    context_after: list[str]

    # 分类
    cwe_id: str | None  # CWE-XXX
    owasp_category: str | None
    vulnerability_type: str

    # 状态
    status: VulnStatus  # open/confirmed/false_positive/fixed/ignored
    assigned_to: UUID | None
    fixed_at: datetime | None
    fixed_commit: str | None

    # AI 分析
    ai_analysis: AIAnalysis | None
    fix_suggestions: list[FixSuggestion]

    # 元数据
    metadata: dict  # 规则特定的元数据
    created_at: datetime
    updated_at: datetime

class Severity(Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"

class VulnStatus(Enum):
    OPEN = "open"
    CONFIRMED = "confirmed"
    FALSE_POSITIVE = "false_positive"
    FIXED = "fixed"
    IGNORED = "ignored"
```

##### AIAnalysis (AI 分析结果)

```python
class AIAnalysis(BaseModel):
    # 漏洞解释
    explanation: str
    attack_scenario: str  # 攻击场景描述
    impact: str  # 影响分析

    # 根因分析
    root_cause: str
    data_flow: list[str] | None  # 数据流追踪

    # 相关漏洞
    related_vulnerabilities: list[str]

    # 参考资料
    references: list[str]

    # LLM 元数据
    model: str
    tokens_used: int
    generated_at: datetime

class FixSuggestion(BaseModel):
    id: str
    title: str
    description: str
    code_diff: str  # unified diff 格式
    fixed_code: str  # 修复后的完整代码
    confidence: float
    is_auto_applicable: bool  # 是否可以自动应用
```

---

### 4.5 API 请求示例

#### 创建扫描任务

```http
POST /api/v1/scans HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json

{
  "project_id": "proj_abc123",
  "type": "diff",
  "branch": "feature/login",
  "commit_sha": "a1b2c3d4e5f6",
  "base_commit": "main"
}
```

**响应**:

```json
{
  "success": true,
  "data": {
    "id": "scan_xyz789",
    "project_id": "proj_abc123",
    "status": "pending",
    "progress": 0,
    "created_at": "2026-03-25T10:30:00Z"
  }
}
```

#### 获取漏洞详情

```http
GET /api/v1/vulnerabilities/vuln_123 HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**响应**:

```json
{
  "success": true,
  "data": {
    "id": "vuln_123",
    "scan_id": "scan_xyz789",
    "title": "SQL Injection in user search",
    "description": "User input is directly concatenated into SQL query...",
    "severity": "critical",
    "confidence": 0.95,
    "file_path": "src/api/search.py",
    "start_line": 45,
    "end_line": 48,
    "snippet": "query = f\"SELECT * FROM users WHERE name = '{name}'\"",
    "cwe_id": "CWE-89",
    "owasp_category": "A03:2021 - Injection",
    "status": "open",
    "ai_analysis": {
      "explanation": "This SQL injection vulnerability allows attackers...",
      "attack_scenario": "An attacker can send a malicious name parameter...",
      "impact": "Data breach, data manipulation, authentication bypass",
      "root_cause": "Direct string concatenation with user input",
      "references": [
        "https://owasp.org/www-community/attacks/SQL_Injection"
      ]
    },
    "fix_suggestions": [
      {
        "id": "fix_001",
        "title": "Use parameterized query",
        "description": "Replace string concatenation with parameterized query",
        "code_diff": "@@ -45,1 +45,1 @@\n-query = f\"SELECT * FROM users WHERE name = '{name}'\"\n+query = \"SELECT * FROM users WHERE name = ?\"",
        "confidence": 0.98,
        "is_auto_applicable": true
      }
    ]
  }
}
```

---

## 5. 开发计划

### 5.1 开发阶段概览

```
┌───────────────────────────────────────────────────────────────────────────┐
│                         CodeGuard AI 开发时间线                            │
└───────────────────────────────────────────────────────────────────────────┘

2026 Q2                    Q3                      Q4                    2027 Q1
  │                         │                       │                       │
  ├─────────────────────────┼───────────────────────┼───────────────────────┤
  │                         │                       │                       │
  │  Phase 1: MVP           │  Phase 2: 差异化      │  Phase 3: 增强功能    │  Phase 4: 规模化
  │  (8 周)                 │  (10 周)              │  (8 周)               │  (持续)
  │                         │                       │                       │
  │  • 核心扫描引擎         │  • AI 攻击检测        │  • 自定义规则         │  • 企业版
  │  • AI 分析修复          │  • Git/CI 集成        │  • 知识库/培训        │  • 私有化部署
  │  • 用户系统             │  • 合规报告           │  • 协作功能           │  • 国际化
  │  • Web 控制台           │  • API 平台           │  • 性能优化           │  • 生态扩展
  │                         │                       │                       │
  ▼                         ▼                       ▼                       ▼
 [内测版]               [公测版]               [正式版 v1.0]           [企业版 v2.0]
```

---

### 5.2 Phase 1: MVP 开发 (8 周)

**目标**: 构建核心功能，验证产品价值

**时间**: 2026-04-01 ~ 2026-05-26

#### Sprint 1-2: 基础架构与用户系统 (2 周)

| 任务 | 负责人 | 交付物 | 验收标准 |
|-----|-------|-------|---------|
| 项目脚手架搭建 | 后端 | 完整项目结构 | 可运行的基础服务 |
| 数据库设计与迁移 | 后端 | Schema + 迁移脚本 | 所有表创建成功 |
| 用户注册/登录 | 后端 | 认证 API | 邮箱注册、JWT 登录 |
| GitHub OAuth | 后端 | OAuth 集成 | GitHub 登录成功 |
| 前端项目初始化 | 前端 | Next.js 项目 | 基础页面可访问 |
| 登录/注册页面 | 前端 | 完整表单 | 表单验证、错误处理 |

#### Sprint 3-4: 扫描引擎核心 (2 周)

| 任务 | 负责人 | 交付物 | 验收标准 |
|-----|-------|-------|---------|
| Semgrep 集成 | 后端 | 扫描模块 | 可执行 Semgrep 扫描 |
| 代码解析器 | 后端 | 多语言解析 | Python/JS/Java/Go 解析 |
| 规则库初始化 | 后端 | 规则集 | 至少 50 条规则 |
| 扫描 API | 后端 | REST API | 创建/查询/取消扫描 |
| 扫描队列 | 后端 | 异步任务 | Redis 队列、任务调度 |
| 项目管理 API | 后端 | CRUD API | 项目增删改查 |

#### Sprint 5-6: AI 分析与前端集成 (2 周)

| 任务 | 负责人 | 交付物 | 验收标准 |
|-----|-------|-------|---------|
| LLM 集成 | 后端 | AI 服务 | OpenAI API 调用 |
| 漏洞分析 Prompt | 后端 | Prompt 模板 | 分析质量达标 |
| 修复建议生成 | 后端 | 修复模块 | 生成可应用代码 |
| 扫描结果页面 | 前端 | 结果展示 | 漏洞列表、详情 |
| 代码高亮展示 | 前端 | Monaco 集成 | 代码定位、高亮 |
| AI 分析交互 | 前端 | 对话界面 | 问答式交互 |

#### Sprint 7-8: 集成测试与发布 (2 周)

| 任务 | 负责人 | 交付物 | 验收标准 |
|-----|-------|-------|---------|
| 端到端测试 | QA | 测试用例 | 覆盖率 > 70% |
| 性能测试 | QA | 性能报告 | 响应时间达标 |
| 安全审计 | 安全 | 审计报告 | 无高危漏洞 |
| 文档编写 | 全员 | 用户手册 | 完整使用指南 |
| 部署上线 | DevOps | 生产环境 | 服务稳定运行 |
| 内测用户邀请 | 产品 | 内测名单 | 50+ 内测用户 |

#### Phase 1 交付物清单

- [ ] 可用的 Web 平台 (https://codeguard.ai)
- [ ] 支持 4 种语言的扫描引擎
- [ ] AI 漏洞分析与修复建议
- [ ] 用户认证与项目管理
- [ ] API 文档 (OpenAPI 格式)
- [ ] 用户手册与快速开始指南
- [ ] 内测用户反馈收集

---

### 5.3 Phase 2: 差异化功能 (10 周)

**目标**: 构建竞争优势，扩大用户基础

**时间**: 2026-05-27 ~ 2026-08-04

#### Sprint 9-10: AI 攻击检测 (2 周)

| 任务 | 交付物 |
|-----|-------|
| 恶意代码检测模型 | 异常代码识别 |
| 依赖投毒检测 | 依赖包风险分析 |
| 后门检测规则 | 逻辑炸弹识别 |
| Prompt 注入检测 | AI 残留痕迹识别 |

#### Sprint 11-12: Git 集成 (2 周)

| 任务 | 交付物 |
|-----|-------|
| GitHub App | 完整 GitHub 集成 |
| GitLab 集成 | GitLab 项目接入 |
| PR/MR 自动扫描 | 代码审查集成 |
| 状态检查 | 通过/失败状态 |

#### Sprint 13-14: CI/CD 集成 (2 周)

| 任务 | 交付物 |
|-----|-------|
| GitHub Action | 官方 Action 发布 |
| GitLab CI 模板 | CI 配置模板 |
| Jenkins 插件 | Jenkins 集成 |
| CLI 工具 | Go CLI 发布 |

#### Sprint 15-16: 合规与 API (2 周)

| 任务 | 交付物 |
|-----|-------|
| OWASP Top 10 报告 | 合规报告生成 |
| PCI DSS 模板 | 合规检查模板 |
| API 开放平台 | 开发者门户 |
| Python SDK | SDK 发布 |
| JavaScript SDK | SDK 发布 |

#### Sprint 17-18: 公测与优化 (2 周)

| 任务 | 交付物 |
|-----|-------|
| 公测发布 | 开放注册 |
| 用户反馈收集 | 反馈分析报告 |
| 性能优化 | 性能提升 50% |
| 付费转化 | 付费用户 100+ |

#### Phase 2 交付物清单

- [ ] AI 攻击检测引擎
- [ ] GitHub/GitLab 完整集成
- [ ] CI/CD 工具链 (Action/CLI/SDK)
- [ ] 合规报告功能
- [ ] 开放 API 平台
- [ ] 100+ 付费用户
- [ ] 1000+ 注册用户

---

### 5.4 Phase 3: 增强功能 (8 周)

**目标**: 提升用户体验，增加粘性

**时间**: 2026-08-05 ~ 2026-09-30

#### Sprint 19-20: 自定义规则 (2 周)

- 可视化规则编辑器
- 规则模板库
- 规则测试沙盒

#### Sprint 21-22: 知识库与培训 (2 周)

- 漏洞知识卡片
- 交互式安全挑战
- 团队安全评分

#### Sprint 23-24: 协作功能 (2 周)

- 漏洞指派与跟踪
- 修复评审流程
- Slack/钉钉通知

#### Sprint 25-26: 正式版发布 (2 周)

- 功能完善
- 性能优化
- v1.0 正式发布

---

### 5.5 Phase 4: 规模化 (持续)

**目标**: 企业市场拓展，商业化成熟

**时间**: 2026-10-01 起

- 企业版功能
- 私有化部署
- 国际化 (i18n)
- 生态扩展
- API 市场上架

---

### 5.6 里程碑与检查点

```
2026-05-26  M1: MVP 内测版发布
    │
    ├── 功能: 核心扫描 + AI 分析
    ├── 用户: 50 内测用户
    └── 指标: 完成首次完整扫描

2026-08-04  M2: 公测版发布
    │
    ├── 功能: Git/CI 集成 + API 平台
    ├── 用户: 1000 注册用户
    └── 指标: 100 付费用户

2026-09-30  M3: v1.0 正式版
    │
    ├── 功能: 完整功能集
    ├── 用户: 5000 注册用户
    └── 指标: 500 付费用户, MRR $15k

2027-03-31  M4: 企业版 v2.0
    │
    ├── 功能: 私有化 + 企业功能
    ├── 用户: 20 企业客户
    └── 指标: 2000 付费用户, MRR $100k
```

---

### 5.7 团队配置

#### Phase 1 (MVP) - 5 人

| 角色 | 人数 | 职责 |
|-----|-----|-----|
| 技术负责人 | 1 | 架构设计、技术决策、代码审查 |
| 后端工程师 | 2 | API 开发、扫描引擎、AI 集成 |
| 前端工程师 | 1 | Web 界面、交互设计 |
| 产品经理 (兼职) | 1 | 需求管理、用户调研 |

#### Phase 2-3 - 8 人

| 角色 | 人数 | 职责 |
|-----|-----|-----|
| 技术负责人 | 1 | 架构演进、技术规划 |
| 后端工程师 | 3 | 服务开发、性能优化 |
| 前端工程师 | 2 | 功能开发、体验优化 |
| DevOps 工程师 | 1 | CI/CD、基础设施 |
| 产品经理 | 1 | 产品规划、市场对接 |

#### Phase 4 - 15+ 人

- 增加销售、客户成功、安全研究员等角色

---

## 6. 成功指标

### 6.1 北极星指标

**活跃扫描项目数 (Monthly Active Scanned Projects)**

```
定义: 每月至少执行一次扫描的独立项目数量

为什么选择这个指标:
1. 直接反映产品核心价值 (代码安全扫描)
2. 与用户留存和付费转化强相关
3. 可衡量产品活跃度和增长

目标:
- M3 (v1.0): 500 MASPs
- M4 (v2.0): 3000 MASPs
```

---

### 6.2 关键指标体系

#### 6.2.1 用户增长指标

| 指标 | 定义 | M1 目标 | M2 目标 | M3 目标 | M4 目标 |
|-----|-----|--------|--------|--------|--------|
| **注册用户数** | 累计注册账号 | 100 | 1,000 | 5,000 | 20,000 |
| **月活用户 (MAU)** | 月度活跃用户 | 50 | 500 | 2,000 | 10,000 |
| **用户增长率** | MoM 增长 | - | 50% | 30% | 20% |
| **用户留存率** | 30 天留存 | 30% | 40% | 50% | 60% |

#### 6.2.2 产品使用指标

| 指标 | 定义 | M1 目标 | M2 目标 | M3 目标 | M4 目标 |
|-----|-----|--------|--------|--------|--------|
| **MASP** | 月活跃扫描项目 | 50 | 300 | 500 | 3,000 |
| **扫描次数** | 月扫描总数 | 100 | 1,000 | 5,000 | 30,000 |
| **漏洞检出数** | 月检出漏洞 | 500 | 5,000 | 25,000 | 150,000 |
| **修复率** | 已修复/总漏洞 | 20% | 35% | 50% | 60% |

#### 6.2.3 商业指标

| 指标 | 定义 | M1 目标 | M2 目标 | M3 目标 | M4 目标 |
|-----|-----|--------|--------|--------|--------|
| **付费用户数** | 付费订阅用户 | 0 | 100 | 500 | 2,000 |
| **付费转化率** | 付费/注册 | 0% | 10% | 10% | 10% |
| **MRR** | 月度经常性收入 | $0 | $3k | $15k | $100k |
| **ARPU** | 人均付费 | - | $30 | $30 | $50 |
| **CAC** | 用户获取成本 | - | $50 | $40 | $30 |
| **LTV** | 用户生命周期价值 | - | $150 | $180 | $300 |

#### 6.2.4 产品质量指标

| 指标 | 定义 | 目标值 | 度量方式 |
|-----|-----|--------|---------|
| **漏洞检出率** | 真实漏洞/检出漏洞 | > 85% | 人工抽样验证 |
| **误报率** | 误报/总检出 | < 15% | 用户反馈 + 抽样 |
| **漏报率** | 未检出/实际存在 | < 10% | 基准测试集 |
| **扫描速度** | 单文件扫描时间 | < 5s | 性能监控 |
| **API 可用性** | 服务可用时间 | > 99.5% | 监控系统 |
| **响应时间** | API P95 响应 | < 500ms | APM 监控 |

#### 6.2.5 用户满意度指标

| 指标 | 定义 | 目标 | 度量方式 |
|-----|-----|-----|---------|
| **NPS** | 净推荐值 | > 40 | 季度调研 |
| **CSAT** | 客户满意度 | > 4.0/5.0 | 功能评分 |
| **功能采用率** | 核心功能使用 | > 60% | 埋点分析 |
| **支持工单** | 月工单数量 | < 100 | 客服系统 |

---

### 6.3 指标仪表盘

```
┌────────────────────────────────────────────────────────────────────────┐
│                     CodeGuard AI Metrics Dashboard                     │
└────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   北极星指标    │  │   用户增长      │  │   商业指标      │
│                 │  │                 │  │                 │
│   MASP          │  │   注册: 1,234   │  │   MRR: $12,340  │
│                 │  │   MAU: 456      │  │   付费: 412     │
│   ▲ 324         │  │                 │  │                 │
│   +15% MoM      │  │   +23% MoM      │  │   +18% MoM      │
└─────────────────┘  └─────────────────┘  └─────────────────┘

┌────────────────────────────────────────────────────────────────────────┐
│                         趋势图 (最近 30 天)                             │
│                                                                        │
│  MASP ┤                        ╭─╮  ╭──╮                              │
│       │                    ╭───╯  ╰──╯  ╰───╮                          │
│       │              ╭─────╯                 ╰─────╮                   │
│       │        ╭─────╯                             ╰─────              │
│       │  ╭─────╯                                         ╭──          │
│       └──┴───────────────────────────────────────────────┴────────────│
│          03/01      03/08      03/15      03/22      03/25             │
└────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────┐  ┌─────────────────────────────────┐
│        漏洞检出分布             │  │        用户来源                 │
│                                 │  │                                 │
│   Critical ████████ 12%         │  │   GitHub  ████████████ 45%     │
│   High     ████████████ 28%     │  │   搜索    ████████ 30%         │
│   Medium   ████████████████ 38% │  │   推荐    ████ 15%             │
│   Low      ████████ 22%         │  │   其他    ██ 10%               │
└─────────────────────────────────┘  └─────────────────────────────────┘
```

---

### 6.4 成功评估框架

#### 6.4.1 评估周期

| 周期 | 评估内容 | 参与者 |
|-----|---------|-------|
| **每日** | 核心指标监控 | 技术团队 |
| **每周** | 增长指标复盘 | 全员 |
| **每月** | 商业指标评估 | 管理层 |
| **每季度** | 战略目标检查 | 董事会 |

#### 6.4.2 决策框架

```
                    指标表现
                       │
         ┌─────────────┼─────────────┐
         │             │             │
         ▼             ▼             ▼
      超出目标      达成目标      未达目标
         │             │             │
         ▼             ▼             ▼
    ┌─────────┐   ┌─────────┐   ┌─────────┐
    │ 加大投入 │   │ 维持现状 │   │ 分析原因 │
    │ 复制成功 │   │ 持续优化 │   │ 调整策略 │
    │ 扩大范围 │   │ 监控趋势 │   │ 必要时   │
    │         │   │         │   │ 削减投入 │
    └─────────┘   └─────────┘   └─────────┘
```

---

### 6.5 风险与应对

| 风险 | 可能性 | 影响 | 应对措施 |
|-----|-------|-----|---------|
| LLM API 成本过高 | 中 | 高 | 模型优化、缓存、多模型策略 |
| 竞品快速复制 | 高 | 中 | 持续创新、构建数据壁垒 |
| 用户付费意愿低 | 中 | 高 | 免费版引流、价值证明、灵活定价 |
| 技术债务积累 | 中 | 中 | 代码审查、技术规划、重构周期 |
| 团队扩张困难 | 低 | 高 | 提前招聘、人才储备、远程协作 |

---

## 附录

### A. 术语表

| 术语 | 定义 |
|-----|-----|
| **SAST** | Static Application Security Testing，静态应用安全测试 |
| **CWE** | Common Weakness Enumeration，通用缺陷枚举 |
| **OWASP** | Open Web Application Security Project |
| **MRR** | Monthly Recurring Revenue，月度经常性收入 |
| **MASP** | Monthly Active Scanned Projects，月活跃扫描项目 |
| **NPS** | Net Promoter Score，净推荐值 |

### B. 参考资源

- [OWASP Top 10 - 2021](https://owasp.org/Top10/)
- [CWE Top 25 - 2023](https://cwe.mitre.org/top25/)
- [Semgrep Documentation](https://semgrep.dev/docs/)
- [CodeQL Documentation](https://codeql.github.com/docs/)
- [GitHub Security Lab](https://securitylab.github.com/)

### C. 变更历史

| 版本 | 日期 | 作者 | 变更内容 |
|-----|-----|-----|---------|
| 1.0 | 2026-03-25 | Claude | 初始版本 |

---

**文档结束**

*本文档将随项目进展持续更新。如有疑问，请联系项目团队。*

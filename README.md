# CodeGuard AI

> AI-Powered Code Security Scanner - Detect vulnerabilities with AI fix suggestions

[中文文档](./README_CN.md)

## Overview

CodeGuard AI is an intelligent code security scanning platform that detects vulnerabilities in your codebase and provides AI-powered fix suggestions. It supports multiple programming languages and integrates seamlessly into your CI/CD pipeline.

## Features

- **Multi-Language Support** - Python, JavaScript, TypeScript, Java, Go
- **Security Rules Engine** - 50+ built-in security rules
- **AI Fix Suggestions** - LLM-powered automatic fix recommendations
- **Multiple Report Formats** - HTML, SARIF, JSON output
- **Python SDK** - Programmatic access to scan engine
- **CLI Tool** - Command-line interface for local scanning
- **GitHub Integration** - CI/CD pipeline integration

## Quick Start

### Installation

```bash
# Using pip
pip install codeguard-ai

# Using SDK
pip install codeguard-sdk

# Or from source
git clone https://github.com/Ming-H/codeguard-ai.git
cd codeguard-ai/backend
pip install -e ".[dev]"
```

### CLI Usage

```bash
# Login
codeguard login --api-key YOUR_API_KEY

# Scan a project
codeguard scan ./my-project

# Scan with specific rules
codeguard scan ./my-project --rules sql-injection,xss

# Output in SARIF format
codeguard scan ./my-project --format sarif --output results.sarif

# List available rules
codeguard rules --language python
```

### Python SDK

```python
from codeguard import CodeGuardClient

# Initialize client
client = CodeGuardClient(api_key="your-api-key")

# Scan code
result = client.scan(
    code="query = f'SELECT * FROM users WHERE id = {user_id}'",
    language="python"
)

# Get vulnerabilities
for vuln in result.vulnerabilities:
    print(f"{vuln.rule_id}: {vuln.message}")
    print(f"  Fix: {vuln.fix_suggestion}")
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  Dashboard  │  │   Projects  │  │      Reports        │  │
│  │             │  │             │  │                     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Gateway                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    Auth     │  │   Rate      │  │    Routing          │  │
│  │             │  │   Limiting  │  │                     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Scan Engine                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    AST      │  │    Rules    │  │      AI Fix         │  │
│  │   Parser    │  │   Engine    │  │     Service         │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Security Rules

### Supported Categories

| Category | Rules | Languages |
|----------|-------|-----------|
| Injection | SQL Injection, Command Injection, LDAP Injection | All |
| Authentication | Hardcoded Credentials, Weak Passwords | All |
| XSS | Reflected XSS, Stored XSS, DOM XSS | JS, TS, Python |
| Crypto | Weak Encryption, Hardcoded Keys | All |
| Path Traversal | Directory Traversal | Python, Java |
| SSRF | Server-Side Request Forgery | Python, JS |

### Example Rules

```yaml
# SQL Injection Detection
id: sql-injection
severity: critical
languages: [python, javascript, java, go]
patterns:
  - "f\"SELECT.*{.*}\""
  - "f'SELECT.*{.*}'"
  - "+ SELECT"
message: "Potential SQL injection vulnerability"
fix: "Use parameterized queries instead of string concatenation"
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/scan` | POST | Scan code for vulnerabilities |
| `/api/v1/projects` | GET | List projects |
| `/api/v1/projects/{id}` | GET | Get project details |
| `/api/v1/scans/{id}` | GET | Get scan results |
| `/api/v1/rules` | GET | List security rules |
| `/api/v1/reports/{id}` | GET | Download report |

## Report Formats

### HTML Report
Interactive dashboard with:
- Vulnerability summary
- Detailed findings
- Code snippets
- Fix suggestions

### SARIF Report
Standard format for CI/CD integration:
- GitHub Advanced Security
- Azure DevOps
- GitLab

### JSON Report
Machine-readable format for:
- Custom integrations
- Automated workflows
- API consumers

## Docker Deployment

```bash
# Using Docker Compose
docker-compose up -d

# Access at http://localhost:3000
```

## Project Structure

```
codeguard-ai/
├── backend/
│   ├── api-gateway/      # API Gateway service
│   ├── scan-engine/      # Core scanning engine
│   │   ├── rules/        # Security rules
│   │   ├── parsers/      # Language parsers
│   │   └── analyzers/    # Code analyzers
│   ├── ai-service/       # AI fix suggestions
│   └── report-generator/ # Report generation
├── frontend/             # React dashboard
├── sdk/                  # Python SDK
├── cli/                  # CLI tool
├── infra/                # Infrastructure configs
└── scripts/              # Utility scripts
```

## License

MIT License

## Contributing

Contributions are welcome! Please read our contributing guidelines before submitting a pull request.

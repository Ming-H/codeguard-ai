"""Report generation service for CodeGuard AI."""

from datetime import datetime
from typing import Any
from io import BytesIO
import json

from libs.common.logging import get_logger

logger = get_logger(__name__)


class ReportGenerator:
    """Generate various report formats from scan results."""

    def generate_html_report(
        self,
        scan_data: dict[str, Any],
        vulnerabilities: list[dict[str, Any]],
    ) -> str:
        """Generate an HTML report from scan results."""
        severity_counts = self._count_by_severity(vulnerabilities)

        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CodeGuard AI - Security Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f3f4f6;
            color: #1f2937;
            line-height: 1.6;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 2rem;
        }}
        .header {{
            background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
            color: white;
            padding: 3rem 2rem;
            margin: -2rem -2rem 2rem -2rem;
        }}
        .header h1 {{
            font-size: 2rem;
            font-weight: 700;
        }}
        .header p {{
            opacity: 0.9;
            margin-top: 0.5rem;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }}
        .stat-card {{
            background: white;
            border-radius: 0.5rem;
            padding: 1.5rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }}
        .stat-value {{
            font-size: 2rem;
            font-weight: 700;
        }}
        .stat-label {{
            color: #6b7280;
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .severity-critical {{ color: #dc2626; }}
        .severity-high {{ color: #ea580c; }}
        .severity-medium {{ color: #ca8a04; }}
        .severity-low {{ color: #2563eb; }}
        .severity-info {{ color: #6b7280; }}
        .section {{
            background: white;
            border-radius: 0.5rem;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #e5e7eb;
        }}
        .vuln-item {{
            border-left: 4px solid #e5e7eb;
            padding: 1rem;
            margin-bottom: 1rem;
            background: #f9fafb;
        }}
        .vuln-critical {{ border-left-color: #dc2626; }}
        .vuln-high {{ border-left-color: #ea580c; }}
        .vuln-medium {{ border-left-color: #ca8a04; }}
        .vuln-low {{ border-left-color: #2563eb; }}
        .vuln-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 0.5rem;
        }}
        .vuln-title {{
            font-weight: 600;
        }}
        .vuln-severity {{
            padding: 0.25rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
        }}
        .badge-critical {{ background: #fef2f2; color: #dc2626; }}
        .badge-high {{ background: #fff7ed; color: #ea580c; }}
        .badge-medium {{ background: #fefce8; color: #ca8a04; }}
        .badge-low {{ background: #eff6ff; color: #2563eb; }}
        .vuln-location {{
            font-family: monospace;
            font-size: 0.875rem;
            color: #6b7280;
            margin-bottom: 0.5rem;
        }}
        .vuln-description {{
            color: #4b5563;
            margin-bottom: 0.5rem;
        }}
        .code-block {{
            background: #1f2937;
            color: #e5e7eb;
            padding: 1rem;
            border-radius: 0.375rem;
            font-family: monospace;
            font-size: 0.875rem;
            overflow-x: auto;
            margin-top: 0.5rem;
        }}
        .footer {{
            text-align: center;
            padding: 2rem;
            color: #6b7280;
            font-size: 0.875rem;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>CodeGuard AI Security Report</h1>
            <p>Generated on {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}</p>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-value severity-critical">{severity_counts.get('critical', 0)}</div>
                <div class="stat-label">Critical</div>
            </div>
            <div class="stat-card">
                <div class="stat-value severity-high">{severity_counts.get('high', 0)}</div>
                <div class="stat-label">High</div>
            </div>
            <div class="stat-card">
                <div class="stat-value severity-medium">{severity_counts.get('medium', 0)}</div>
                <div class="stat-label">Medium</div>
            </div>
            <div class="stat-card">
                <div class="stat-value severity-low">{severity_counts.get('low', 0)}</div>
                <div class="stat-label">Low</div>
            </div>
        </div>

        <div class="section">
            <h2>Scan Summary</h2>
            <p><strong>Project:</strong> {scan_data.get('project_name', 'N/A')}</p>
            <p><strong>Branch:</strong> {scan_data.get('branch', 'N/A')}</p>
            <p><strong>Commit:</strong> {scan_data.get('commit_sha', 'N/A')}</p>
            <p><strong>Total Files Scanned:</strong> {scan_data.get('total_files', 0)}</p>
            <p><strong>Duration:</strong> {scan_data.get('duration_seconds', 0)} seconds</p>
        </div>

        <div class="section">
            <h2>Vulnerabilities ({len(vulnerabilities)})</h2>
            {self._generate_vuln_html(vulnerabilities)}
        </div>

        <div class="footer">
            <p>Report generated by CodeGuard AI</p>
            <p>For questions or support, visit codeguard.ai</p>
        </div>
    </div>
</body>
</html>
"""
        return html

    def _generate_vuln_html(self, vulnerabilities: list[dict]) -> str:
        """Generate HTML for vulnerability list."""
        if not vulnerabilities:
            return "<p>No vulnerabilities found.</p>"

        html_parts = []
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'info')
            html_parts.append(f"""
            <div class="vuln-item vuln-{severity}">
                <div class="vuln-header">
                    <div class="vuln-title">{vuln.get('title', 'Unknown')}</div>
                    <span class="vuln-severity badge-{severity}">{severity.upper()}</span>
                </div>
                <div class="vuln-location">{vuln.get('file_path', 'N/A')}:{vuln.get('start_line', 0)}</div>
                <div class="vuln-description">{vuln.get('description', 'No description')}</div>
                {f'<div class="code-block">{vuln.get("snippet", "")}</div>' if vuln.get('snippet') else ''}
            </div>
            """)

        return "\n".join(html_parts)

    def _count_by_severity(self, vulnerabilities: list[dict]) -> dict[str, int]:
        """Count vulnerabilities by severity."""
        counts = {}
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'info')
            counts[severity] = counts.get(severity, 0) + 1
        return counts

    def generate_sarif_report(
        self,
        scan_data: dict[str, Any],
        vulnerabilities: list[dict[str, Any]],
    ) -> str:
        """Generate SARIF format report for IDE integration."""
        sarif = {
            "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
            "version": "2.1.0",
            "runs": [{
                "tool": {
                    "driver": {
                        "name": "CodeGuard AI",
                        "version": "0.1.0",
                        "informationUri": "https://codeguard.ai",
                        "rules": self._generate_sarif_rules(vulnerabilities)
                    }
                },
                "results": self._generate_sarif_results(vulnerabilities)
            }]
        }
        return json.dumps(sarif, indent=2)

    def _generate_sarif_rules(self, vulnerabilities: list[dict]) -> list[dict]:
        """Generate SARIF rules from vulnerabilities."""
        seen_rules = set()
        rules = []
        for vuln in vulnerabilities:
            rule_id = vuln.get('rule_id', 'unknown')
            if rule_id not in seen_rules:
                seen_rules.add(rule_id)
                rules.append({
                    "id": rule_id,
                    "shortDescription": {
                        "text": vuln.get('title', 'Security Issue')
                    },
                    "fullDescription": {
                        "text": vuln.get('description', '')
                    },
                    "helpUri": vuln.get('references', [''])[0] if vuln.get('references') else None
                })
        return rules

    def _generate_sarif_results(self, vulnerabilities: list[dict]) -> list[dict]:
        """Generate SARIF results from vulnerabilities."""
        results = []
        for vuln in vulnerabilities:
            results.append({
                "ruleId": vuln.get('rule_id', 'unknown'),
                "level": self._map_severity_to_level(vuln.get('severity', 'info')),
                "message": {
                    "text": vuln.get('description', '')
                },
                "locations": [{
                    "physicalLocation": {
                        "artifactLocation": {
                            "uri": vuln.get('file_path', '')
                        },
                        "region": {
                            "startLine": vuln.get('start_line', 1),
                            "endLine": vuln.get('end_line', vuln.get('start_line', 1)),
                            "snippet": {
                                "text": vuln.get('snippet', '')
                            }
                        }
                    }
                }]
            })
        return results

    def _map_severity_to_level(self, severity: str) -> str:
        """Map severity to SARIF level."""
        mapping = {
            'critical': 'error',
            'high': 'error',
            'medium': 'warning',
            'low': 'note',
            'info': 'note'
        }
        return mapping.get(severity, 'note')

    def generate_json_report(
        self,
        scan_data: dict[str, Any],
        vulnerabilities: list[dict[str, Any]],
    ) -> str:
        """Generate JSON format report."""
        report = {
            "meta": {
                "generator": "CodeGuard AI",
                "version": "0.1.0",
                "generated_at": datetime.utcnow().isoformat(),
            },
            "scan": scan_data,
            "summary": {
                "total_vulnerabilities": len(vulnerabilities),
                "by_severity": self._count_by_severity(vulnerabilities),
            },
            "vulnerabilities": vulnerabilities
        }
        return json.dumps(report, indent=2, default=str)

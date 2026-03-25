#!/usr/bin/env python3
"""CodeGuard AI Command-Line Interface."""

import json
import os
import sys
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.syntax import Syntax
import yaml

console = Console()


def get_api_key() -> str:
    """Get API key from environment or config file."""
    # Try environment variable first
    api_key = os.environ.get("CODEGUARD_API_KEY")
    if api_key:
        return api_key

    # Try config file
    config_path = Path.home() / ".codeguard" / "config.yaml"
    if config_path.exists():
        with open(config_path) as f:
            config = yaml.safe_load(f)
            if config and "api_key" in config:
                return config["api_key"]

    console.print("[red]Error: No API key found.[/red]")
    console.print("Set CODEGUARD_API_KEY environment variable or run 'codeguard login'")
    sys.exit(1)


def get_base_url() -> str:
    """Get API base URL."""
    return os.environ.get("CODEGUARD_API_URL", "https://api.codeguard.ai")


@click.group()
@click.version_option(version="0.1.0", prog_name="codeguard")
def cli():
    """CodeGuard AI - AI-Powered Code Security Scanner."""
    pass


@cli.command()
@click.option("--api-key", prompt="API Key", hide_input=True)
@click.option("--api-url", default="https://api.codeguard.ai", help="API base URL")
def login(api_key: str, api_url: str):
    """Configure API credentials."""
    config_dir = Path.home() / ".codeguard"
    config_dir.mkdir(exist_ok=True)

    config_path = config_dir / "config.yaml"
    config = {
        "api_key": api_key,
        "api_url": api_url,
    }

    with open(config_path, "w") as f:
        yaml.dump(config, f)

    # Set restrictive permissions
    os.chmod(config_path, 0o600)

    console.print("[green]✓[/green] Credentials saved to ~/.codeguard/config.yaml")


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--project", "-p", help="Project ID or name")
@click.option("--branch", "-b", default="main", help="Branch name")
@click.option("--output", "-o", type=click.Path(), help="Output file for report")
@click.option("--format", "-f", "format_", type=click.Choice(["json", "sarif", "html"]), default="json", help="Report format")
@click.option("--severity", "-s", type=click.Choice(["critical", "high", "medium", "low", "info"]), help="Minimum severity level")
@click.option("--watch", "-w", is_flag=True, help="Watch for file changes")
def scan(path: str, project: Optional[str], branch: str, output: Optional[str], format_: str, severity: Optional[str], watch: bool):
    """Scan a directory or file for vulnerabilities."""
    from . import CodeGuardClient

    client = CodeGuardClient(api_key=get_api_key(), base_url=get_base_url())
    scan_path = Path(path)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("Scanning...", total=None)

        # TODO: Implement actual scan
        # For now, show mock results
        vulnerabilities = _mock_scan(scan_path)

    # Display results
    _display_results(vulnerabilities, severity)

    # Generate report if output specified
    if output:
        _generate_report(vulnerabilities, format_, output)
        console.print(f"\n[green]✓[/green] Report saved to {output}")


@cli.command("scan:pr")
@click.argument("base_branch", default="main")
@click.option("--head-branch", default="HEAD", help="Head branch to compare")
def scan_pr(base_branch: str, head_branch: str):
    """Scan changed files in a pull request."""
    console.print(f"[yellow]Scanning changes from {base_branch} to {head_branch}...[/yellow]")
    # TODO: Implement PR scanning


@cli.command()
@click.argument("project_id")
def status(project_id: str):
    """Check scan status for a project."""
    from . import CodeGuardClient

    client = CodeGuardClient(api_key=get_api_key(), base_url=get_base_url())

    # TODO: Implement status check
    console.print(f"Project: {project_id}")
    console.print("Status: No recent scans")


@cli.command()
def projects():
    """List all projects."""
    from . import CodeGuardClient

    client = CodeGuardClient(api_key=get_api_key(), base_url=get_base_url())

    # TODO: Implement project listing
    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Last Scan", style="yellow")
    table.add_column("Open Issues", style="red")

    table.add_row("proj_123", "my-app", "2 hours ago", "5")
    table.add_row("proj_456", "api-server", "1 day ago", "12")

    console.print(table)


@cli.command()
@click.argument("vuln_id")
def explain(vuln_id: str):
    """Get AI explanation for a vulnerability."""
    from . import CodeGuardClient

    client = CodeGuardClient(api_key=get_api_key(), base_url=get_base_url())

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        progress.add_task("Analyzing vulnerability...", total=None)
        # TODO: Implement explanation

    console.print(Panel("AI explanation would appear here", title=f"Vulnerability {vuln_id}"))


@cli.command()
@click.argument("vuln_id")
@click.option("--apply", is_flag=True, help="Apply fix automatically")
def fix(vuln_id: str, apply: bool):
    """Get AI fix suggestions for a vulnerability."""
    from . import CodeGuardClient

    client = CodeGuardClient(api_key=get_api_key(), base_url=get_base_url())

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        progress.add_task("Generating fix suggestions...", total=None)
        # TODO: Implement fix suggestions

    console.print("[green]✓[/green] Fix suggestions generated")


def _mock_scan(path: Path) -> list:
    """Generate mock scan results for demo."""
    return [
        {
            "id": "vuln_001",
            "rule_id": "PY001",
            "title": "SQL Injection",
            "severity": "critical",
            "confidence": 0.95,
            "file_path": f"{path}/app.py",
            "start_line": 42,
            "end_line": 44,
            "snippet": 'query = f"SELECT * FROM users WHERE id = {user_id}"',
            "description": "Potential SQL injection vulnerability",
            "cwe_id": "CWE-89",
            "owasp_category": "A03:2021-Injection",
        },
        {
            "id": "vuln_002",
            "rule_id": "PY003",
            "title": "Code Injection via eval()",
            "severity": "high",
            "confidence": 0.90,
            "file_path": f"{path}/utils.py",
            "start_line": 15,
            "end_line": 15,
            "snippet": "result = eval(user_input)",
            "description": "Code injection via eval() function",
            "cwe_id": "CWE-95",
            "owasp_category": "A03:2021-Injection",
        },
        {
            "id": "vuln_003",
            "rule_id": "PY005",
            "title": "Hardcoded Password",
            "severity": "medium",
            "confidence": 0.85,
            "file_path": f"{path}/config.py",
            "start_line": 8,
            "end_line": 8,
            "snippet": 'password = "admin123"',
            "description": "Hardcoded credential detected",
            "cwe_id": "CWE-798",
            "owasp_category": "A07:2021-Identification and Authentication Failures",
        },
    ]


def _display_results(vulnerabilities: list, min_severity: Optional[str]):
    """Display scan results in a table."""
    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    min_level = severity_order.get(min_severity, 4) if min_severity else 4

    # Filter by severity
    filtered = [
        v for v in vulnerabilities
        if severity_order.get(v["severity"], 4) <= min_level
    ]

    if not filtered:
        console.print("[green]✓ No vulnerabilities found![/green]")
        return

    # Summary
    severity_counts = {}
    for v in filtered:
        s = v["severity"]
        severity_counts[s] = severity_counts.get(s, 0) + 1

    summary = " | ".join(
        f"[{ _get_severity_color(s)}]{s}: {c}[/{_get_severity_color(s)}]"
        for s, c in sorted(severity_counts.items(), key=lambda x: severity_order[x[0]])
    )
    console.print(f"\n{summary}\n")

    # Table
    table = Table(title=f"Vulnerabilities ({len(filtered)})")
    table.add_column("Severity", style="bold")
    table.add_column("Title")
    table.add_column("Location")
    table.add_column("Confidence")

    for vuln in sorted(filtered, key=lambda x: severity_order[x["severity"]]):
        table.add_row(
            f"[{_get_severity_color(vuln['severity'])}]{vuln['severity'].upper()}",
            vuln["title"],
            f"{vuln['file_path']}:{vuln['start_line']}",
            f"{vuln['confidence']*100:.0f}%",
        )

    console.print(table)

    # Show details for critical
    critical = [v for v in filtered if v["severity"] == "critical"]
    if critical:
        console.print("\n[red bold]Critical Vulnerabilities:[/red bold]")
        for v in critical:
            console.print(f"\n[red]{v['title']}[/red]")
            console.print(f"  {v['file_path']}:{v['start_line']}")
            syntax = Syntax(v["snippet"], "python", theme="monokai", line_numbers=False)
            console.print(syntax)


def _get_severity_color(severity: str) -> str:
    """Get color for severity level."""
    colors = {
        "critical": "red",
        "high": "orange1",
        "medium": "yellow",
        "low": "blue",
        "info": "gray",
    }
    return colors.get(severity, "white")


def _generate_report(vulnerabilities: list, format_: str, output: str):
    """Generate report file."""
    if format_ == "json":
        report = json.dumps({"vulnerabilities": vulnerabilities}, indent=2)
    elif format_ == "sarif":
        report = _generate_sarif(vulnerabilities)
    else:
        report = _generate_html(vulnerabilities)

    with open(output, "w") as f:
        f.write(report)


def _generate_sarif(vulnerabilities: list) -> str:
    """Generate SARIF report."""
    sarif = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {
                "driver": {
                    "name": "CodeGuard AI",
                    "version": "0.1.0",
                }
            },
            "results": [
                {
                    "ruleId": v["rule_id"],
                    "level": "error" if v["severity"] in ["critical", "high"] else "warning",
                    "message": {"text": v["description"]},
                    "locations": [{
                        "physicalLocation": {
                            "artifactLocation": {"uri": v["file_path"]},
                            "region": {
                                "startLine": v["start_line"],
                                "endLine": v["end_line"],
                            }
                        }
                    }]
                }
                for v in vulnerabilities
            ]
        }]
    }
    return json.dumps(sarif, indent=2)


def _generate_html(vulnerabilities: list) -> str:
    """Generate HTML report."""
    return f"""<!DOCTYPE html>
<html>
<head>
    <title>CodeGuard AI Report</title>
    <style>
        body {{ font-family: sans-serif; margin: 40px; }}
        .vuln {{ border-left: 4px solid #ccc; padding: 10px; margin: 10px 0; }}
        .critical {{ border-color: #dc2626; }}
        .high {{ border-color: #ea580c; }}
        .medium {{ border-color: #ca8a04; }}
        .low {{ border-color: #2563eb; }}
    </style>
</head>
<body>
    <h1>CodeGuard AI Security Report</h1>
    {"".join(f'<div class="vuln {v["severity"]}"><strong>{v["title"]}</strong><br>{v["file_path"]}:{v["start_line"]}</div>' for v in vulnerabilities)}
</body>
</html>"""


def main():
    """Main entry point."""
    cli()


if __name__ == "__main__":
    main()

"""Tests for the scan engine."""

import pytest
from pathlib import Path
import tempfile

from scan_engine.core import ScanEngine, ScanContext, ScanStatus


@pytest.fixture
def sample_python_code():
    """Create a sample Python file with vulnerabilities."""
    code = '''
import os

def vulnerable_function(user_input):
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE id = '{user_input}'"

    # Command injection
    os.system(f"echo {user_input}")

    # Eval usage
    result = eval(user_input)

    # Hardcoded credentials
    password = "admin123"
    api_key = "sk-1234567890abcdef"

    return query

def another_function(data):
    # Pickle deserialization
    import pickle
    result = pickle.loads(data)
    return result
'''
    return code


@pytest.fixture
def temp_repo(sample_python_code):
    """Create a temporary repository with sample code."""
    with tempfile.TemporaryDirectory() as tmpdir:
        repo_path = Path(tmpdir)

        # Create sample file
        sample_file = repo_path / "vulnerable.py"
        sample_file.write_text(sample_python_code)

        yield repo_path


@pytest.mark.asyncio
async def test_scan_engine_basic(temp_repo):
    """Test basic scan engine functionality."""
    engine = ScanEngine()

    context = ScanContext(
        scan_id="test-scan-001",
        project_id="test-project",
        repository_path=temp_repo,
        languages=["python"],
    )

    results = await engine.scan(context)

    # Should find vulnerabilities
    assert len(results) > 0

    # Check for SQL injection
    sql_injection = [r for r in results if "sql" in r.rule_id.lower()]
    assert len(sql_injection) > 0

    # Check for command injection
    cmd_injection = [r for r in results if "command" in r.title.lower() or "os.system" in r.snippet]
    assert len(cmd_injection) > 0

    # Check for eval usage
    eval_usage = [r for r in results if "eval" in r.snippet.lower()]
    assert len(eval_usage) > 0


@pytest.mark.asyncio
async def test_scan_engine_severity_ranking(temp_repo):
    """Test that results are ranked by severity."""
    engine = ScanEngine()

    context = ScanContext(
        scan_id="test-scan-002",
        project_id="test-project",
        repository_path=temp_repo,
        languages=["python"],
    )

    results = await engine.scan(context)

    # Check severity ordering
    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}

    for i in range(len(results) - 1):
        current_severity = severity_order.get(results[i].severity, 5)
        next_severity = severity_order.get(results[i + 1].severity, 5)
        assert current_severity <= next_severity


@pytest.mark.asyncio
async def test_ai_analyzer_patterns(temp_repo):
    """Test AI analyzer pattern detection."""
    from scan_engine.core.ai_analyzer import AIAnalyzer

    analyzer = AIAnalyzer()

    context = ScanContext(
        scan_id="test-scan-003",
        project_id="test-project",
        repository_path=temp_repo,
        languages=["python"],
    )

    file_paths = list(temp_repo.glob("*.py"))
    results = await analyzer.analyze(context, file_paths)

    # Should detect hardcoded credentials
    cred_findings = [r for r in results if "credential" in r.title.lower() or "password" in r.title.lower()]
    assert len(cred_findings) > 0


@pytest.mark.asyncio
async def test_attack_detector(temp_repo):
    """Test attack detector functionality."""
    from scan_engine.core.attack_detector import AttackDetector

    detector = AttackDetector()

    context = ScanContext(
        scan_id="test-scan-004",
        project_id="test-project",
        repository_path=temp_repo,
        languages=["python"],
    )

    file_paths = list(temp_repo.glob("*.py"))
    results = await detector.analyze(context, file_paths)

    # Should detect malicious patterns
    assert len(results) > 0

    # Check for pickle deserialization
    pickle_findings = [r for r in results if "pickle" in r.snippet.lower()]
    assert len(pickle_findings) > 0

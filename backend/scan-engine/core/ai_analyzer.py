"""AI-powered vulnerability analyzer."""

import asyncio
from pathlib import Path
from typing import Any

from libs.common.config import settings
from libs.common.logging import get_logger

from . import BaseAnalyzer, ScanContext, ScanResult

logger = get_logger(__name__)


class AIAnalyzer(BaseAnalyzer):
    """AI-powered code analysis for deeper vulnerability understanding."""

    def __init__(self) -> None:
        self._llm_client = None

    @property
    def name(self) -> str:
        return "ai-analyzer"

    @property
    def supported_languages(self) -> list[str]:
        return ["python", "javascript", "typescript", "java", "go"]

    async def analyze(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[ScanResult]:
        """Perform AI-powered analysis on code files."""
        logger.info(f"Running AI analysis on {len(file_paths)} files")

        results = []

        # Analyze files in batches to avoid rate limits
        batch_size = 5
        for i in range(0, len(file_paths), batch_size):
            batch = file_paths[i : i + batch_size]
            batch_results = await self._analyze_batch(context, batch)
            results.extend(batch_results)

            # Rate limiting
            if i + batch_size < len(file_paths):
                await asyncio.sleep(1)

        return results

    async def _analyze_batch(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[ScanResult]:
        """Analyze a batch of files."""
        results = []

        for file_path in file_paths:
            try:
                file_results = await self._analyze_file(file_path)
                results.extend(file_results)
            except Exception as e:
                logger.error(f"AI analysis failed for {file_path}: {e}")

        return results

    async def _analyze_file(self, file_path: Path) -> list[ScanResult]:
        """Analyze a single file for vulnerabilities."""
        try:
            code = file_path.read_text(encoding="utf-8")
        except Exception:
            return []

        # Skip very large files
        if len(code) > 50000:
            return []

        # Check for suspicious patterns
        suspicious_patterns = await self._detect_suspicious_patterns(code, file_path)

        return suspicious_patterns

    async def _detect_suspicious_patterns(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect suspicious patterns using AI."""
        results = []

        # Simple heuristic-based detection for MVP
        # In production, this would use LLM for deeper analysis

        patterns = [
            (
                "eval(",
                "AI001",
                "high",
                "Dynamic code execution",
                "Use of eval() can lead to code injection vulnerabilities",
                "CWE-95",
                "A03:2021-Injection",
            ),
            (
                "exec(",
                "AI002",
                "high",
                "Dynamic code execution",
                "Use of exec() can lead to code injection vulnerabilities",
                "CWE-95",
                "A03:2021-Injection",
            ),
            (
                "subprocess.call(",
                "AI003",
                "medium",
                "Subprocess call",
                "Review subprocess calls for command injection",
                "CWE-78",
                "A03:2021-Injection",
            ),
            (
                "pickle.loads(",
                "AI004",
                "critical",
                "Unsafe deserialization",
                "Pickle deserialization can execute arbitrary code",
                "CWE-502",
                "A08:2021-Software and Data Integrity Failures",
            ),
            (
                "yaml.load(",
                "AI005",
                "high",
                "Unsafe YAML loading",
                "yaml.load() without Loader can execute arbitrary code",
                "CWE-502",
                "A08:2021-Software and Data Integrity Failures",
            ),
            (
                "password",
                "AI006",
                "low",
                "Potential hardcoded credential",
                "Variable name suggests hardcoded password",
                "CWE-798",
                "A07:2021-Identification and Authentication Failures",
            ),
            (
                "api_key",
                "AI007",
                "low",
                "Potential hardcoded credential",
                "Variable name suggests hardcoded API key",
                "CWE-798",
                "A07:2021-Identification and Authentication Failures",
            ),
        ]

        lines = code.split("\n")
        for i, line in enumerate(lines, 1):
            for pattern, rule_id, severity, title, desc, cwe, owasp in patterns:
                if pattern in line.lower():
                    results.append(
                        ScanResult(
                            file_path=str(file_path),
                            rule_id=rule_id,
                            severity=severity,
                            confidence=0.7,  # Lower confidence for heuristic detection
                            title=title,
                            description=desc,
                            start_line=i,
                            end_line=i,
                            snippet=line.strip(),
                            cwe_id=cwe,
                            owasp_category=owasp,
                            metadata={"analyzer": "ai-heuristic"},
                        )
                    )

        return results

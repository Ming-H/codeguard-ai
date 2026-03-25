"""Semgrep-based SAST analyzer."""

import asyncio
import json
import subprocess
from pathlib import Path
from typing import Any

from libs.common.config import settings
from libs.common.logging import get_logger

from . import BaseAnalyzer, ScanContext, ScanResult

logger = get_logger(__name__)


class SASTAnalyzer(BaseAnalyzer):
    """Static Application Security Testing using Semgrep."""

    @property
    def name(self) -> str:
        return "sast"

    @property
    def supported_languages(self) -> list[str]:
        return [
            "python", "javascript", "typescript",
            "java", "go", "rust", "c", "cpp",
            "php", "ruby", "swift", "kotlin",
        ]

    async def analyze(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[ScanResult]:
        """Run Semgrep analysis on files."""
        logger.info(f"Running SAST analysis on {len(file_paths)} files")

        # Build semgrep command
        cmd = self._build_command(context, file_paths)

        try:
            # Run semgrep
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=context.timeout_seconds,
            )

            if process.returncode not in (0, 1):
                logger.error(f"Semgrep failed: {stderr.decode()}")
                return []

            # Parse results
            return self._parse_results(stdout.decode())

        except asyncio.TimeoutError:
            logger.error("SAST analysis timed out")
            return []
        except Exception as e:
            logger.error(f"SAST analysis error: {e}")
            return []

    def _build_command(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[str]:
        """Build semgrep command."""
        cmd = [
            "semgrep",
            "--json",
            "--metrics=off",
            "--timeout", str(context.timeout_seconds),
        ]

        # Add rules
        if context.rules:
            for rule in context.rules:
                cmd.extend(["--config", rule])
        else:
            # Use default rules
            cmd.extend(["--config", "p/default"])
            cmd.extend(["--config", "p/owasp-top-ten"])
            cmd.extend(["--config", "p/cwe-top-25"])

        # Add custom rules path if exists
        rules_path = Path(settings.semgrep_rules_path)
        if rules_path.exists():
            cmd.extend(["--config", str(rules_path)])

        # Add exclude patterns
        for pattern in context.exclude_patterns:
            cmd.extend(["--exclude", pattern])

        # Add file paths
        cmd.extend([str(p) for p in file_paths])

        return cmd

    def _parse_results(self, output: str) -> list[ScanResult]:
        """Parse semgrep JSON output."""
        results = []

        try:
            data = json.loads(output)
        except json.JSONDecodeError:
            logger.error("Failed to parse semgrep output")
            return results

        for finding in data.get("results", []):
            result = ScanResult(
                file_path=finding.get("path", ""),
                rule_id=finding.get("check_id", "unknown"),
                severity=self._map_severity(
                    finding.get("extra", {}).get("severity", "INFO")
                ),
                confidence=0.9,  # Semgrep has high confidence
                title=finding.get("extra", {}).get("message", "Security issue found"),
                description=finding.get("extra", {}).get(
                    "lines", "No description available"
                ),
                start_line=finding.get("start", {}).get("line", 0),
                end_line=finding.get("end", {}).get("line", 0),
                snippet=finding.get("extra", {}).get("lines", ""),
                cwe_id=self._extract_cwe(finding),
                owasp_category=self._extract_owasp(finding),
                metadata={
                    "semgrep_id": finding.get("check_id"),
                    "metadata": finding.get("extra", {}).get("metadata", {}),
                },
            )
            results.append(result)

        return results

    def _map_severity(self, semgrep_severity: str) -> str:
        """Map semgrep severity to our severity levels."""
        mapping = {
            "ERROR": "high",
            "WARNING": "medium",
            "INFO": "low",
        }
        return mapping.get(semgrep_severity.upper(), "info")

    def _extract_cwe(self, finding: dict) -> str | None:
        """Extract CWE ID from finding metadata."""
        metadata = finding.get("extra", {}).get("metadata", {})
        cwe = metadata.get("cwe") or metadata.get("cwe-id")
        if cwe:
            if isinstance(cwe, list):
                cwe = cwe[0]
            return f"CWE-{cwe}" if not str(cwe).startswith("CWE-") else str(cwe)
        return None

    def _extract_owasp(self, finding: dict) -> str | None:
        """Extract OWASP category from finding metadata."""
        metadata = finding.get("extra", {}).get("metadata", {})
        owasp = metadata.get("owasp") or metadata.get("owasp-category")
        if owasp:
            if isinstance(owasp, list):
                owasp = owasp[0]
            return owasp
        return None

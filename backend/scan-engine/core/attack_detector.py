"""AI Attack Detection - Detects AI-generated malicious code patterns."""

import asyncio
import re
from pathlib import Path
from typing import Any

from libs.common.logging import get_logger

from . import BaseAnalyzer, ScanContext, ScanResult

logger = get_logger(__name__)


class AttackDetector(BaseAnalyzer):
    """Detect AI-generated attack patterns and malicious code."""

    @property
    def name(self) -> str:
        return "attack-detector"

    @property
    def supported_languages(self) -> list[str]:
        return ["python", "javascript", "typescript", "java", "go", "php", "ruby"]

    async def analyze(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[ScanResult]:
        """Detect AI attack patterns in code."""
        logger.info(f"Running attack detection on {len(file_paths)} files")

        results = []

        for file_path in file_paths:
            try:
                file_results = await self._detect_attacks(file_path)
                results.extend(file_results)
            except Exception as e:
                logger.error(f"Attack detection failed for {file_path}: {e}")

        return results

    async def _detect_attacks(self, file_path: Path) -> list[ScanResult]:
        """Detect various attack patterns."""
        results = []

        try:
            code = file_path.read_text(encoding="utf-8")
        except Exception:
            return []

        # 1. Detect malicious code injection patterns
        results.extend(self._detect_malicious_injection(code, file_path))

        # 2. Detect data exfiltration
        results.extend(self._detect_data_exfiltration(code, file_path))

        # 3. Detect backdoor patterns
        results.extend(self._detect_backdoors(code, file_path))

        # 4. Detect obfuscated code
        results.extend(self._detect_obfuscation(code, file_path))

        # 5. Detect prompt injection residues
        results.extend(self._detect_prompt_injection(code, file_path))

        return results

    def _detect_malicious_injection(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect malicious code injection patterns."""
        results = []
        lines = code.split("\n")

        patterns = [
            (
                r"base64\.b64decode\s*\(",
                "ATK001",
                "Base64 decode execution",
                "Potential obfuscated code execution via base64",
            ),
            (
                r"__import__\s*\(\s*['\"]os['\"]\s*\)",
                "ATK002",
                "Dynamic OS import",
                "Suspicious dynamic import of os module",
            ),
            (
                r"compile\s*\(.*exec",
                "ATK003",
                "Compile and exec",
                "Pattern suggests dynamic code compilation and execution",
            ),
            (
                r"getattr\s*\([^)]*,\s*['\"]__",
                "ATK004",
                "Dunder attribute access",
                "Accessing dunder attributes dynamically is suspicious",
            ),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, rule_id, title, desc in patterns:
                if re.search(pattern, line):
                    results.append(
                        ScanResult(
                            file_path=str(file_path),
                            rule_id=rule_id,
                            severity="high",
                            confidence=0.8,
                            title=title,
                            description=desc,
                            start_line=i,
                            end_line=i,
                            snippet=line.strip(),
                            cwe_id="CWE-94",
                            owasp_category="A03:2021-Injection",
                            metadata={"category": "ai-attack", "type": "malicious-injection"},
                        )
                    )

        return results

    def _detect_data_exfiltration(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect potential data exfiltration channels."""
        results = []
        lines = code.split("\n")

        patterns = [
            (
                r"requests\.(?:post|get|put)\s*\([^)]*https?://(?!localhost|127\.0\.0\.1)",
                "ATK010",
                "External HTTP request",
                "Code makes HTTP request to external server",
            ),
            (
                r"socket\.connect\s*\(",
                "ATK011",
                "Raw socket connection",
                "Direct socket connection may be used for data exfiltration",
            ),
            (
                r"urllib\.request\.urlopen\s*\(",
                "ATK012",
                "URL open request",
                "Opening URLs may be used for data exfiltration",
            ),
            (
                r"os\.environ\[",
                "ATK013",
                "Environment access",
                "Accessing environment variables - check for credential theft",
            ),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, rule_id, title, desc in patterns:
                if re.search(pattern, line):
                    results.append(
                        ScanResult(
                            file_path=str(file_path),
                            rule_id=rule_id,
                            severity="medium",
                            confidence=0.6,
                            title=title,
                            description=desc,
                            start_line=i,
                            end_line=i,
                            snippet=line.strip(),
                            cwe_id="CWE-359",
                            owasp_category="A01:2021-Broken Access Control",
                            metadata={"category": "ai-attack", "type": "data-exfiltration"},
                        )
                    )

        return results

    def _detect_backdoors(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect backdoor and logic bomb patterns."""
        results = []
        lines = code.split("\n")

        patterns = [
            (
                r"time\.sleep\s*\(\s*\d{5,}",
                "ATK020",
                "Long sleep - potential time bomb",
                "Very long sleep may indicate a time-based trigger",
            ),
            (
                r"if\s+(?:time\.time|datetime)\s*[><]",
                "ATK021",
                "Time-based condition",
                "Time-based conditional may be a logic bomb trigger",
            ),
            (
                r"__builtins__",
                "ATK022",
                "Builtins access",
                "Direct access to __builtins__ is suspicious",
            ),
            (
                r"input\s*\(\s*\)\s*;.*exec",
                "ATK023",
                "Input then exec",
                "Pattern suggests accepting and executing user input",
            ),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, rule_id, title, desc in patterns:
                if re.search(pattern, line):
                    results.append(
                        ScanResult(
                            file_path=str(file_path),
                            rule_id=rule_id,
                            severity="critical",
                            confidence=0.7,
                            title=title,
                            description=desc,
                            start_line=i,
                            end_line=i,
                            snippet=line.strip(),
                            cwe_id="CWE-507",
                            owasp_category="A09:2021-Security Logging and Monitoring Failures",
                            metadata={"category": "ai-attack", "type": "backdoor"},
                        )
                    )

        return results

    def _detect_obfuscation(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect code obfuscation patterns."""
        results = []

        # Check for high entropy strings (potential encoded data)
        lines = code.split("\n")
        for i, line in enumerate(lines, 1):
            # Check for very long base64-like strings
            b64_pattern = r"[A-Za-z0-9+/=]{50,}"
            if re.search(b64_pattern, line):
                results.append(
                    ScanResult(
                        file_path=str(file_path),
                        rule_id="ATK030",
                        severity="medium",
                        confidence=0.5,
                        title="Potential obfuscated data",
                        description="Long base64-like string detected",
                        start_line=i,
                        end_line=i,
                        snippet=line.strip()[:100] + "...",
                        metadata={"category": "ai-attack", "type": "obfuscation"},
                    )
                )

        return results

    def _detect_prompt_injection(
        self,
        code: str,
        file_path: Path,
    ) -> list[ScanResult]:
        """Detect prompt injection residue patterns."""
        results = []
        lines = code.split("\n")

        # Common prompt injection patterns
        patterns = [
            (
                r"ignore (?:all )?(?:previous|above) instructions",
                "ATK040",
                "Prompt injection pattern",
                "Text matches common prompt injection phrase",
            ),
            (
                r"system:\s*you are",
                "ATK041",
                "System prompt fragment",
                "Found system prompt-like text in code",
            ),
            (
                r"disregard (?:all )?(?:safety|security)",
                "ATK042",
                "Safety bypass attempt",
                "Text suggests attempt to bypass safety measures",
            ),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, rule_id, title, desc in patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    results.append(
                        ScanResult(
                            file_path=str(file_path),
                            rule_id=rule_id,
                            severity="high",
                            confidence=0.9,
                            title=title,
                            description=desc,
                            start_line=i,
                            end_line=i,
                            snippet=line.strip(),
                            metadata={"category": "ai-attack", "type": "prompt-injection"},
                        )
                    )

        return results

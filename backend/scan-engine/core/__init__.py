"""Scan Engine - Core scanning pipeline."""

import asyncio
import json
import subprocess
import tempfile
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any

from libs.common.logging import get_logger

logger = get_logger(__name__)


class ScanStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class ScanResult:
    """Result of a code scan."""

    file_path: str
    rule_id: str
    severity: str
    confidence: float
    title: str
    description: str
    start_line: int
    end_line: int
    snippet: str
    cwe_id: str | None = None
    owasp_category: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ScanContext:
    """Context for a scan operation."""

    scan_id: str
    project_id: str
    repository_path: Path
    languages: list[str]
    rules: list[str] | None = None
    exclude_patterns: list[str] = field(default_factory=list)
    max_workers: int = 4
    timeout_seconds: int = 300


class BaseAnalyzer(ABC):
    """Abstract base class for code analyzers."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Analyzer name."""
        pass

    @property
    @abstractmethod
    def supported_languages(self) -> list[str]:
        """Languages supported by this analyzer."""
        pass

    @abstractmethod
    async def analyze(
        self,
        context: ScanContext,
        file_paths: list[Path],
    ) -> list[ScanResult]:
        """Analyze files and return results."""
        pass


class ScanEngine:
    """Main scanning engine that orchestrates multiple analyzers."""

    def __init__(self) -> None:
        self.analyzers: list[BaseAnalyzer] = []
        self._register_default_analyzers()

    def _register_default_analyzers(self) -> None:
        """Register default analyzers."""
        from .sast_analyzer import SASTAnalyzer
        from .ai_analyzer import AIAnalyzer
        from .attack_detector import AttackDetector

        self.analyzers.extend([
            SASTAnalyzer(),
            AIAnalyzer(),
            AttackDetector(),
        ])

    def register_analyzer(self, analyzer: BaseAnalyzer) -> None:
        """Register a custom analyzer."""
        self.analyzers.append(analyzer)
        logger.info(f"Registered analyzer: {analyzer.name}")

    async def scan(self, context: ScanContext) -> list[ScanResult]:
        """Execute scan with all applicable analyzers."""
        logger.info(f"Starting scan {context.scan_id} for project {context.project_id}")

        all_results: list[ScanResult] = []

        # Get all files to scan
        file_paths = self._collect_files(context)
        logger.info(f"Found {len(file_paths)} files to scan")

        # Group files by language
        files_by_lang = self._group_files_by_language(file_paths)

        # Run analyzers in parallel
        tasks = []
        for analyzer in self.analyzers:
            # Filter files for this analyzer
            applicable_files = []
            for lang in analyzer.supported_languages:
                applicable_files.extend(files_by_lang.get(lang, []))

            if applicable_files:
                tasks.append(analyzer.analyze(context, applicable_files))

        # Execute all analyzers
        results = await asyncio.gather(*tasks, return_exceptions=True)

        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Analyzer {self.analyzers[i].name} failed: {result}")
            else:
                all_results.extend(result)

        # Deduplicate and rank results
        all_results = self._deduplicate_results(all_results)
        all_results = self._rank_results(all_results)

        logger.info(f"Scan complete. Found {len(all_results)} issues")
        return all_results

    def _collect_files(self, context: ScanContext) -> list[Path]:
        """Collect all files to scan."""
        files = []
        for ext in self._get_all_extensions():
            files.extend(context.repository_path.rglob(f"*{ext}"))

        # Apply exclude patterns
        if context.exclude_patterns:
            import fnmatch
            filtered = []
            for f in files:
                skip = any(
                    fnmatch.fnmatch(str(f), pattern)
                    for pattern in context.exclude_patterns
                )
                if not skip:
                    filtered.append(f)
            files = filtered

        return files

    def _get_all_extensions(self) -> list[str]:
        """Get all supported file extensions."""
        return [
            ".py", ".js", ".ts", ".jsx", ".tsx",
            ".java", ".go", ".rs", ".c", ".cpp",
            ".php", ".rb", ".swift", ".kt",
        ]

    def _group_files_by_language(
        self,
        file_paths: list[Path]
    ) -> dict[str, list[Path]]:
        """Group files by programming language."""
        ext_to_lang = {
            ".py": "python",
            ".js": "javascript",
            ".ts": "typescript",
            ".jsx": "javascript",
            ".tsx": "typescript",
            ".java": "java",
            ".go": "go",
            ".rs": "rust",
            ".c": "c",
            ".cpp": "cpp",
            ".php": "php",
            ".rb": "ruby",
        }

        grouped: dict[str, list[Path]] = {}
        for path in file_paths:
            lang = ext_to_lang.get(path.suffix)
            if lang:
                grouped.setdefault(lang, []).append(path)

        return grouped

    def _deduplicate_results(
        self,
        results: list[ScanResult]
    ) -> list[ScanResult]:
        """Remove duplicate findings."""
        seen = set()
        unique = []
        for r in results:
            key = (r.file_path, r.rule_id, r.start_line)
            if key not in seen:
                seen.add(key)
                unique.append(r)
        return unique

    def _rank_results(self, results: list[ScanResult]) -> list[ScanResult]:
        """Rank results by severity and confidence."""
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
        return sorted(
            results,
            key=lambda r: (severity_order.get(r.severity, 5), -r.confidence)
        )

"""AI Fix Suggestion Service for CodeGuard AI."""

import json
from typing import Any
from dataclasses import dataclass

from libs.common.config import settings
from libs.common.logging import get_logger
from libs.common.exceptions import LLMError

logger = get_logger(__name__)


@dataclass
class FixSuggestion:
    """Represents a fix suggestion for a vulnerability."""
    id: str
    title: str
    description: str
    code_diff: str
    fixed_code: str | None
    confidence: float
    is_auto_applicable: bool
    explanation: str


class AIFixService:
    """Service for generating AI-powered fix suggestions."""

    def __init__(self) -> None:
        self._client = None

    async def analyze_vulnerability(
        self,
        vulnerability: dict[str, Any],
        context_code: str | None = None,
    ) -> dict[str, Any]:
        """Perform deep AI analysis of a vulnerability.

        Args:
            vulnerability: Vulnerability data
            context_code: Additional code context

        Returns:
            AI analysis result
        """
        prompt = self._build_analysis_prompt(vulnerability, context_code)

        try:
            response = await self._call_llm(prompt)
            return self._parse_analysis_response(response)
        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            raise LLMError(f"Failed to analyze vulnerability: {e}")

    async def generate_fix_suggestions(
        self,
        vulnerability: dict[str, Any],
        context_code: str | None = None,
    ) -> list[FixSuggestion]:
        """Generate fix suggestions for a vulnerability.

        Args:
            vulnerability: Vulnerability data
            context_code: Additional code context

        Returns:
            List of fix suggestions
        """
        prompt = self._build_fix_prompt(vulnerability, context_code)

        try:
            response = await self._call_llm(prompt)
            return self._parse_fix_response(response)
        except Exception as e:
            logger.error(f"Fix generation failed: {e}")
            return []

    def _build_analysis_prompt(
        self,
        vulnerability: dict[str, Any],
        context_code: str | None,
    ) -> str:
        """Build prompt for vulnerability analysis."""
        return f"""You are a security expert analyzing a code vulnerability.

VULNERABILITY DETAILS:
- Title: {vulnerability.get('title', 'Unknown')}
- Rule ID: {vulnerability.get('rule_id', 'N/A')}
- Severity: {vulnerability.get('severity', 'Unknown')}
- File: {vulnerability.get('file_path', 'N/A')}
- Line: {vulnerability.get('start_line', 'N/A')}
- CWE: {vulnerability.get('cwe_id', 'N/A')}
- OWASP: {vulnerability.get('owasp_category', 'N/A')}

VULNERABLE CODE:
```
{vulnerability.get('snippet', 'N/A')}
```

{f'CONTEXT CODE:\\n```\n{context_code}\n```' if context_code else ''}

Provide a comprehensive analysis in JSON format:
{{
    "root_cause": "Explain the root cause of this vulnerability",
    "attack_scenario": "Describe a realistic attack scenario",
    "impact": "Describe the potential impact if exploited",
    "data_flow": ["Step 1", "Step 2", "Step 3"],
    "references": ["URL to relevant documentation"],
    "recommendation": "General recommendation to fix"
}}

Respond ONLY with valid JSON."""

    def _build_fix_prompt(
        self,
        vulnerability: dict[str, Any],
        context_code: str | None,
    ) -> str:
        """Build prompt for fix generation."""
        return f"""You are a security expert providing code fixes.

VULNERABILITY DETAILS:
- Title: {vulnerability.get('title', 'Unknown')}
- Severity: {vulnerability.get('severity', 'Unknown')}
- File: {vulnerability.get('file_path', 'N/A')}
- Line: {vulnerability.get('start_line', 'N/A')}

VULNERABLE CODE:
```
{vulnerability.get('snippet', 'N/A')}
```

{f'CONTEXT CODE:\\n```\n{context_code}\n```' if context_code else ''}

Provide 1-3 fix suggestions in JSON format:
{{
    "suggestions": [
        {{
            "title": "Short fix title",
            "description": "Detailed description of the fix",
            "code_diff": "Unified diff format showing the changes",
            "fixed_code": "Complete fixed code snippet",
            "confidence": 0.95,
            "is_auto_applicable": true,
            "explanation": "Why this fix works"
        }}
    ]
}}

Guidelines:
- Prefer secure-by-default solutions
- Minimize code changes when possible
- Consider backwards compatibility
- Set is_auto_applicable to true only if the fix is safe to apply automatically

Respond ONLY with valid JSON."""

    def _parse_analysis_response(self, response: str) -> dict[str, Any]:
        """Parse AI analysis response."""
        try:
            # Try to extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response[json_start:json_end]
                return json.loads(json_str)
        except json.JSONDecodeError:
            pass

        # Return default structure if parsing fails
        return {
            "root_cause": "Unable to analyze",
            "attack_scenario": "Analysis failed",
            "impact": "Unknown",
            "data_flow": [],
            "references": [],
            "recommendation": "Review manually"
        }

    def _parse_fix_response(self, response: str) -> list[FixSuggestion]:
        """Parse AI fix response into suggestions."""
        suggestions = []

        try:
            # Try to extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response[json_start:json_end]
                data = json.loads(json_str)

                for i, item in enumerate(data.get('suggestions', [])):
                    suggestions.append(FixSuggestion(
                        id=f"fix-{i+1}",
                        title=item.get('title', 'Fix'),
                        description=item.get('description', ''),
                        code_diff=item.get('code_diff', ''),
                        fixed_code=item.get('fixed_code'),
                        confidence=float(item.get('confidence', 0.8)),
                        is_auto_applicable=item.get('is_auto_applicable', False),
                        explanation=item.get('explanation', ''),
                    ))
        except (json.JSONDecodeError, ValueError) as e:
            logger.error(f"Failed to parse fix response: {e}")

        return suggestions

    async def _call_llm(self, prompt: str) -> str:
        """Call LLM API."""
        # For MVP, return mock response
        # In production, this would call OpenAI/Anthropic API
        if settings.openai_api_key:
            return await self._call_openai(prompt)
        elif settings.anthropic_api_key:
            return await self._call_anthropic(prompt)
        else:
            return self._mock_response(prompt)

    async def _call_openai(self, prompt: str) -> str:
        """Call OpenAI API."""
        try:
            import openai
            client = openai.AsyncOpenAI(api_key=settings.openai_api_key)

            response = await client.chat.completions.create(
                model=settings.llm_model,
                messages=[
                    {"role": "system", "content": "You are a security expert assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=settings.llm_temperature,
                max_tokens=settings.llm_max_tokens,
            )

            return response.choices[0].message.content or ""
        except Exception as e:
            logger.error(f"OpenAI API call failed: {e}")
            raise

    async def _call_anthropic(self, prompt: str) -> str:
        """Call Anthropic API."""
        try:
            import anthropic
            client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)

            response = await client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=settings.llm_max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ],
            )

            return response.content[0].text
        except Exception as e:
            logger.error(f"Anthropic API call failed: {e}")
            raise

    def _mock_response(self, prompt: str) -> str:
        """Generate mock response for testing."""
        if "analysis" in prompt.lower():
            return json.dumps({
                "root_cause": "User input is directly concatenated into a sensitive operation",
                "attack_scenario": "An attacker could inject malicious input that gets executed",
                "impact": "Potential code execution or data breach",
                "data_flow": ["User provides input", "Input is concatenated", "Operation executes"],
                "references": ["https://owasp.org/www-community/attacks"],
                "recommendation": "Use parameterized queries and input validation"
            })
        else:
            return json.dumps({
                "suggestions": [{
                    "title": "Use parameterized query",
                    "description": "Replace string concatenation with parameterized query",
                    "code_diff": "- query = f\"SELECT * FROM users WHERE id = '{user_id}'\"\n+ query = \"SELECT * FROM users WHERE id = ?\"\n+ cursor.execute(query, (user_id,))",
                    "fixed_code": "query = \"SELECT * FROM users WHERE id = ?\"\ncursor.execute(query, (user_id,))",
                    "confidence": 0.95,
                    "is_auto_applicable": True,
                    "explanation": "Parameterized queries prevent SQL injection by separating code from data"
                }]
            })

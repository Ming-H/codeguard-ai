"""CodeGuard AI Python SDK Client."""

from typing import Optional, List, Dict, Any, Iterator
from dataclasses import dataclass
import json

import httpx

from .models import (
    Project,
    Scan,
    Vulnerability,
    ScanResult,
    FixSuggestion,
)
from .exceptions import (
    CodeGuardError,
    AuthenticationError,
    NotFoundError,
    ValidationError,
)


@dataclass
class CodeGuardClient:
    """Client for interacting with CodeGuard AI API.

    Example:
        >>> client = CodeGuardClient(api_key="your-api-key")
        >>> scan = client.scans.create(project_id="proj_123")
        >>> for vuln in scan.vulnerabilities():
        ...     print(f"{vuln.severity}: {vuln.title}")
    """

    api_key: str
    base_url: str = "https://api.codeguard.ai"
    timeout: int = 30

    def __post_init__(self):
        self._client = httpx.Client(
            base_url=self.base_url,
            timeout=self.timeout,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
        )

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def close(self):
        """Close the HTTP client."""
        self._client.close()

    def _request(
        self,
        method: str,
        path: str,
        **kwargs,
    ) -> Dict[str, Any]:
        """Make an HTTP request."""
        response = self._client.request(method, path, **kwargs)

        if response.status_code == 401:
            raise AuthenticationError("Invalid API key")
        elif response.status_code == 404:
            raise NotFoundError(f"Resource not found: {path}")
        elif response.status_code == 422:
            raise ValidationError(response.json().get("detail", "Validation error"))
        elif response.status_code >= 400:
            raise CodeGuardError(f"API error: {response.status_code}")

        return response.json()

    @property
    def projects(self) -> "ProjectsAPI":
        """Access projects API."""
        return ProjectsAPI(self)

    @property
    def scans(self) -> "ScansAPI":
        """Access scans API."""
        return ScansAPI(self)

    @property
    def vulnerabilities(self) -> "VulnerabilitiesAPI":
        """Access vulnerabilities API."""
        return VulnerabilitiesAPI(self)


class ProjectsAPI:
    """Projects API."""

    def __init__(self, client: CodeGuardClient):
        self._client = client

    def list(
        self,
        page: int = 1,
        page_size: int = 20,
    ) -> List[Project]:
        """List all projects."""
        data = self._client._request(
            "GET",
            "/api/v1/projects",
            params={"page": page, "page_size": page_size},
        )
        return [Project.from_dict(item) for item in data.get("data", {}).get("items", [])]

    def get(self, project_id: str) -> Project:
        """Get a project by ID."""
        data = self._client._request("GET", f"/api/v1/projects/{project_id}")
        return Project.from_dict(data)

    def create(
        self,
        name: str,
        org_id: str,
        description: Optional[str] = None,
    ) -> Project:
        """Create a new project."""
        data = self._client._request(
            "POST",
            "/api/v1/projects",
            json={
                "name": name,
                "org_id": org_id,
                "description": description,
            },
        )
        return Project.from_dict(data)

    def delete(self, project_id: str) -> None:
        """Delete a project."""
        self._client._request("DELETE", f"/api/v1/projects/{project_id}")


class ScansAPI:
    """Scans API."""

    def __init__(self, client: CodeGuardClient):
        self._client = client

    def create(
        self,
        project_id: str,
        scan_type: str = "full",
        branch: Optional[str] = None,
        commit_sha: Optional[str] = None,
    ) -> Scan:
        """Create and start a new scan."""
        data = self._client._request(
            "POST",
            "/api/v1/scans",
            json={
                "project_id": project_id,
                "scan_type": scan_type,
                "branch": branch,
                "commit_sha": commit_sha,
            },
        )
        return Scan.from_dict(data)

    def get(self, scan_id: str) -> Scan:
        """Get scan details."""
        data = self._client._request("GET", f"/api/v1/scans/{scan_id}")
        return Scan.from_dict(data)

    def wait_for_completion(
        self,
        scan_id: str,
        timeout: int = 300,
        poll_interval: int = 5,
    ) -> Scan:
        """Wait for a scan to complete."""
        import time
        start_time = time.time()

        while True:
            scan = self.get(scan_id)
            if scan.status in ("completed", "failed", "cancelled"):
                return scan

            if time.time() - start_time > timeout:
                raise CodeGuardError(f"Scan timed out after {timeout} seconds")

            time.sleep(poll_interval)

    def results(
        self,
        scan_id: str,
        severity: Optional[str] = None,
    ) -> ScanResult:
        """Get scan results."""
        params = {}
        if severity:
            params["severity"] = severity

        data = self._client._request(
            "GET",
            f"/api/v1/scans/{scan_id}/results",
            params=params,
        )
        return ScanResult.from_dict(data)


class VulnerabilitiesAPI:
    """Vulnerabilities API."""

    def __init__(self, client: CodeGuardClient):
        self._client = client

    def get(self, vuln_id: str) -> Vulnerability:
        """Get vulnerability details."""
        data = self._client._request("GET", f"/api/v1/vulnerabilities/{vuln_id}")
        return Vulnerability.from_dict(data)

    def analyze(self, vuln_id: str) -> Dict[str, Any]:
        """Request AI analysis of a vulnerability."""
        return self._client._request(
            "POST",
            f"/api/v1/vulnerabilities/{vuln_id}/analyze",
        )

    def fixes(self, vuln_id: str) -> List[FixSuggestion]:
        """Get fix suggestions for a vulnerability."""
        data = self._client._request(
            "GET",
            f"/api/v1/vulnerabilities/{vuln_id}/fixes",
        )
        return [FixSuggestion.from_dict(item) for item in data]

    def update_status(
        self,
        vuln_id: str,
        status: str,
        assigned_to: Optional[str] = None,
    ) -> None:
        """Update vulnerability status."""
        self._client._request(
            "PUT",
            f"/api/v1/vulnerabilities/{vuln_id}/status",
            json={
                "new_status": status,
                "assigned_to": assigned_to,
            },
        )

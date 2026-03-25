"use client";

import { useState } from "react";
import { Vulnerability, scansApi } from "@/lib/api";
import { Button } from "@/components/common/Button";
import { SeverityBadge } from "@/components/dashboard/Dashboard";

interface ScanResultsProps {
  scanId: string;
}

export function ScanResults({ scanId }: ScanResultsProps) {
  const [vulnerabilities, setVulnerabilities] = useState<Vulnerability[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedVuln, setSelectedVuln] = useState<Vulnerability | null>(null);

  // Fetch vulnerabilities
  React.useEffect(() => {
    const fetchResults = async () => {
      try {
        const response = await scansApi.getResults(scanId);
        setVulnerabilities(response.data.items || []);
      } catch (error) {
        console.error("Failed to fetch scan results:", error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchResults();
  }, [scanId]);

  // Group vulnerabilities by severity
  const groupedVulns = vulnerabilities.reduce(
    (acc, vuln) => {
      const severity = vuln.severity;
      if (!acc[severity]) acc[severity] = [];
      acc[severity].push(vuln);
      return acc;
    },
    {} as Record<string, Vulnerability[]>
  );

  if (isLoading) {
    return (
      <div className="flex h-64 items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-4 border-primary border-t-transparent" />
      </div>
    );
  }

  return (
    <div className="grid grid-cols-12 gap-6">
      {/* Sidebar */}
      <div className="col-span-3 bg-white rounded-lg shadow p-4">
        <h3 className="text-sm font-medium text-gray-900 mb-4">Filter by Severity</h3>
        <div className="space-y-2">
          {["critical", "high", "medium", "low", "info"].map((severity) => (
            <button
              key={severity}
              className="flex items-center justify-between w-full px-3 py-2 rounded-md hover:bg-gray-50"
              onClick={() => {
                // TODO: Filter by severity
              }}
            >
              <div className="flex items-center gap-2">
                <SeverityBadge severity={severity} />
                <span className="text-sm capitalize">{severity}</span>
              </div>
              <span className="text-sm text-gray-500">
                {groupedVulns[severity]?.length || 0}
              </span>
            </button>
          ))}
        </div>

        <div className="mt-6">
          <h3 className="text-sm font-medium text-gray-900 mb-4">Quick Stats</h3>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-500">Total Issues</span>
              <span className="font-medium">{vulnerabilities.length}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-500">Critical</span>
              <span className="font-medium text-red-600">
                {groupedVulnscritical?.length || 0}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-500">High</span>
              <span className="font-medium text-orange-600">
                {groupedVulnshigh?.length || 0}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Main content */}
      <div className="col-span-9">
        {selectedVuln ? (
          <VulnerabilityDetail
            vulnerability={selectedVuln}
            onClose={() => setSelectedVuln(null)}
          />
        ) : (
          <div className="bg-white rounded-lg shadow">
            <div className="divide-y divide-gray-200">
              {vulnerabilities.length === 0 ? (
                <div className="p-8 text-center text-gray-500">
                  No vulnerabilities found
                </div>
              ) : (
                vulnerabilities.map((vuln) => (
                  <button
                    key={vuln.id}
                    className="w-full p-4 text-left hover:bg-gray-50 transition-colors"
                    onClick={() => setSelectedVuln(vuln)}
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex items-start gap-3">
                        <SeverityBadge severity={vuln.severity} />
                        <div>
                          <p className="font-medium text-gray-900">{vuln.title}</p>
                          <p className="text-sm text-gray-500 mt-1">
                            {vuln.file_path}:{vuln.start_line}
                          </p>
                        </div>
                      </div>
                      <span className="text-sm text-gray-400">
                        {Math.round(vuln.confidence * 100)}% confidence
                      </span>
                    </div>
                  </button>
                ))
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function VulnerabilityDetail({
  vulnerability,
  onClose,
}: {
  vulnerability: Vulnerability;
  onClose: () => void;
}) {
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [aiAnalysis, setAiAnalysis] = useState<any>(null);

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    try {
      const response = await scansApi.analyzeVulnerability(vulnerability.id);
      setAiAnalysis(response.data);
    } catch (error) {
      console.error("Analysis failed:", error);
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow h-full overflow-auto">
      <div className="sticky top-0 bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between">
        <h3 className="text-lg font-medium text-gray-900">{vulnerability.title}</h3>
        <button
          onClick={onClose}
          className="text-gray-400 hover:text-gray-600"
        >
          <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <div className="p-6 space-y-6">
        {/* Severity and confidence */}
        <div className="flex items-center gap-4">
          <SeverityBadge severity={vulnerability.severity} />
          <span className="text-sm text-gray-500">
            {Math.round(vulnerability.confidence * 100)}% confidence
          </span>
        </div>

        {/* Description */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-2">Description</h4>
          <p className="text-sm text-gray-600">{vulnerability.description}</p>
        </div>

        {/* Location */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-2">Location</h4>
          <p className="text-sm text-gray-600 font-mono">
            {vulnerability.file_path}:{vulnerability.start_line}
          </p>
        </div>

        {/* Code snippet */}
        <div>
          <h4 className="text-sm font-medium text-gray-900 mb-2">Code</h4>
          <pre className="bg-gray-50 rounded-md p-4 text-sm overflow-x-auto font-mono">
            <code>{vulnerability.snippet}</code>
          </pre>
        </div>

        {/* AI Analysis */}
        <div className="border-t border-gray-200 pt-6">
          {aiAnalysis ? (
            <div className="space-y-4">
              <h4 className="text-sm font-medium text-gray-900">AI Analysis</h4>
              <div>
                <h5 className="text-xs font-medium text-gray-700 mb-1">Root Cause</h5>
                <p className="text-sm text-gray-600">{aiAnalysis.root_cause}</p>
              </div>
              <div>
                <h5 className="text-xs font-medium text-gray-700 mb-1">Attack Scenario</h5>
                <p className="text-sm text-gray-600">{aiAnalysis.attack_scenario}</p>
              </div>
              <div>
                <h5 className="text-xs font-medium text-gray-700 mb-1">Impact</h5>
                <p className="text-sm text-gray-600">{aiAnalysis.impact}</p>
              </div>
            </div>
          ) : (
            <Button
              onClick={handleAnalyze}
              isLoading={isAnalyzing}
              variant="outline"
              size="sm"
            >
              {isAnalyzing ? "Analyzing..." : "Request AI Analysis"}
            </Button>
          )}
        </div>
      </div>
    </div>
  );
}

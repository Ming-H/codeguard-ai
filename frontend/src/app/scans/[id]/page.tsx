"use client";

import { useState } from "react";
import { useRouter, useParams } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { scansApi, vulnerabilitiesApi } from "@/lib/api";
import { Button } from "@/components/common/Button";

export default function ScanDetailPage() {
  const router = useRouter();
  const params = useParams();
  const scanId = params.id as string;
  const [selectedVuln, setSelectedVuln] = useState<string | null>(null);

  // Fetch scan
  const { data: scan, isLoading } = useQuery({
    queryKey: ["scan", scanId],
    queryFn: () => scansApi.get(scanId),
  });

  // Fetch results
  const { data: resultsData } = useQuery({
    queryKey: ["scan-results", scanId],
    queryFn: () => scansApi.getResults(scanId),
  });

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-4 border-primary border-t-transparent" />
      </div>
    );
  }

  const vulnerabilities = resultsData?.data?.items || [];
  const scanData = scan?.data;

  // Group by severity
  const bySeverity = vulnerabilities.reduce((acc: any, v: any) => {
    const sev = v.severity;
    if (!acc[sev]) acc[sev] = [];
    acc[sev].push(v);
    return acc;
  }, {});

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <button
                onClick={() => router.back()}
                className="text-gray-400 hover:text-gray-600"
              >
                <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                </svg>
              </button>
              <div>
                <h1 className="text-xl font-bold text-gray-900">
                  Scan Results
                </h1>
                <p className="text-sm text-gray-500">
                  {scanData?.branch} • {scanData?.commit_sha?.substring(0, 8)}
                </p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <Button variant="outline" onClick={() => {
                // Download report
              }}>
                Export Report
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Summary Stats */}
        <div className="grid grid-cols-1 md:grid-cols-5 gap-4 mb-8">
          <div className="bg-white rounded-lg shadow p-4 text-center">
            <p className="text-2xl font-bold text-gray-900">
              {scanData?.total_vulnerabilities || 0}
            </p>
            <p className="text-xs text-gray-500">Total Issues</p>
          </div>
          <div className="bg-red-50 rounded-lg shadow p-4 text-center">
            <p className="text-2xl font-bold text-red-600">
              {scanData?.critical_count || 0}
            </p>
            <p className="text-xs text-red-500">Critical</p>
          </div>
          <div className="bg-orange-50 rounded-lg shadow p-4 text-center">
            <p className="text-2xl font-bold text-orange-600">
              {scanData?.high_count || 0}
            </p>
            <p className="text-xs text-orange-500">High</p>
          </div>
          <div className="bg-yellow-50 rounded-lg shadow p-4 text-center">
            <p className="text-2xl font-bold text-yellow-600">
              {scanData?.medium_count || 0}
            </p>
            <p className="text-xs text-yellow-500">Medium</p>
          </div>
          <div className="bg-blue-50 rounded-lg shadow p-4 text-center">
            <p className="text-2xl font-bold text-blue-600">
              {scanData?.low_count || 0}
            </p>
            <p className="text-xs text-blue-500">Low</p>
          </div>
        </div>

        {/* Main Content */}
        <div className="grid grid-cols-12 gap-6">
          {/* Vulnerability List */}
          <div className="col-span-4 bg-white rounded-lg shadow">
            <div className="p-4 border-b border-gray-200">
              <h2 className="font-medium text-gray-900">Vulnerabilities</h2>
            </div>
            <div className="divide-y divide-gray-100 max-h-[600px] overflow-y-auto">
              {vulnerabilities.length === 0 ? (
                <div className="p-8 text-center text-gray-500">
                  No vulnerabilities found
                </div>
              ) : (
                vulnerabilities.map((vuln: any) => (
                  <button
                    key={vuln.id}
                    onClick={() => setSelectedVuln(vuln.id)}
                    className={`w-full p-3 text-left hover:bg-gray-50 transition-colors ${
                      selectedVuln === vuln.id ? "bg-primary-50" : ""
                    }`}
                  >
                    <div className="flex items-start gap-2">
                      <span
                        className={`inline-flex items-center rounded px-1.5 py-0.5 text-xs font-medium ${
                          vuln.severity === "critical"
                            ? "bg-red-100 text-red-800"
                            : vuln.severity === "high"
                            ? "bg-orange-100 text-orange-800"
                            : vuln.severity === "medium"
                            ? "bg-yellow-100 text-yellow-800"
                            : "bg-blue-100 text-blue-800"
                        }`}
                      >
                        {vuln.severity.charAt(0).toUpperCase()}
                      </span>
                      <div className="flex-1 min-w-0">
                        <p className="text-sm font-medium text-gray-900 truncate">
                          {vuln.title}
                        </p>
                        <p className="text-xs text-gray-500 truncate">
                          {vuln.file_path?.split("/").pop()}:{vuln.start_line}
                        </p>
                      </div>
                    </div>
                  </button>
                ))
              )}
            </div>
          </div>

          {/* Vulnerability Detail */}
          <div className="col-span-8 bg-white rounded-lg shadow">
            {selectedVuln ? (
              <VulnerabilityDetail vulnId={selectedVuln} />
            ) : (
              <div className="h-full flex items-center justify-center text-gray-500 p-8">
                Select a vulnerability to view details
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

function VulnerabilityDetail({ vulnId }: { vulnId: string }) {
  const { data: vuln, isLoading } = useQuery({
    queryKey: ["vulnerability", vulnId],
    queryFn: () => vulnerabilitiesApi.get(vulnId),
  });

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-6 w-6 border-2 border-primary border-t-transparent" />
      </div>
    );
  }

  const data = vuln?.data;

  return (
    <div className="p-6">
      {/* Header */}
      <div className="flex items-start justify-between mb-6">
        <div>
          <h2 className="text-lg font-semibold text-gray-900">{data?.title}</h2>
          <p className="text-sm text-gray-500 mt-1">
            {data?.file_path}:{data?.start_line}
          </p>
        </div>
        <span
          className={`inline-flex items-center rounded-full px-3 py-1 text-sm font-medium ${
            data?.severity === "critical"
              ? "bg-red-100 text-red-800"
              : data?.severity === "high"
              ? "bg-orange-100 text-orange-800"
              : data?.severity === "medium"
              ? "bg-yellow-100 text-yellow-800"
              : "bg-blue-100 text-blue-800"
          }`}
        >
          {data?.severity?.toUpperCase()}
        </span>
      </div>

      {/* Description */}
      <div className="mb-6">
        <h3 className="text-sm font-medium text-gray-900 mb-2">Description</h3>
        <p className="text-sm text-gray-600">{data?.description}</p>
      </div>

      {/* Code Snippet */}
      {data?.snippet && (
        <div className="mb-6">
          <h3 className="text-sm font-medium text-gray-900 mb-2">Code</h3>
          <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 text-sm overflow-x-auto">
            <code>{data.snippet}</code>
          </pre>
        </div>
      )}

      {/* Classification */}
      <div className="grid grid-cols-2 gap-4 mb-6">
        {data?.cwe_id && (
          <div>
            <h3 className="text-xs font-medium text-gray-500 uppercase">CWE</h3>
            <p className="text-sm text-gray-900">{data.cwe_id}</p>
          </div>
        )}
        {data?.owasp_category && (
          <div>
            <h3 className="text-xs font-medium text-gray-500 uppercase">OWASP</h3>
            <p className="text-sm text-gray-900">{data.owasp_category}</p>
          </div>
        )}
      </div>

      {/* Actions */}
      <div className="flex items-center gap-3">
        <Button onClick={() => {
          // Request AI analysis
        }}>
          Request AI Analysis
        </Button>
        <Button variant="outline" onClick={() => {
          // Get fix suggestions
        }}>
          Get Fix Suggestions
        </Button>
      </div>
    </div>
  );
}

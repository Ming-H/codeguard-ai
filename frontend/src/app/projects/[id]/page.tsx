"use client";

import { useState } from "react";
import { useRouter, useParams } from "next/navigation";
import { useQuery, useMutation } from "@tanstack/react-query";
import { Button } from "@/components/common/Button";
import { projectsApi, scansApi } from "@/lib/api";
import toast from "react-hot-toast";

export default function ProjectDetailPage() {
  const router = useRouter();
  const params = useParams();
  const projectId = params.id as string;
  const [isScanning, setIsScanning] = useState(false);

  // Fetch project
  const { data: project, isLoading } = useQuery({
    queryKey: ["project", projectId],
    queryFn: () => projectsApi.get(projectId),
  });

  // Fetch scans
  const { data: scansData, refetch: refetchScans } = useQuery({
    queryKey: ["scans", projectId],
    queryFn: () => scansApi.list({ project_id: projectId, page_size: 10 }),
  });

  // Start scan mutation
  const startScan = useMutation({
    mutationFn: () => scansApi.create({
      project_id: projectId,
      scan_type: "full",
    }),
    onSuccess: () => {
      toast.success("Scan started!");
      refetchScans();
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || "Failed to start scan");
    },
  });

  const handleStartScan = async () => {
    setIsScanning(true);
    try {
      await startScan.mutateAsync();
    } finally {
      setIsScanning(false);
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-4 border-primary border-t-transparent" />
      </div>
    );
  }

  const scans = scansData?.data?.items || [];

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
                  {project?.data?.name || "Project"}
                </h1>
                <p className="text-sm text-gray-500">
                  {project?.data?.repo_url || "No repository connected"}
                </p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <Button
                variant="outline"
                onClick={() => router.push(`/projects/${projectId}/settings`)}
              >
                Settings
              </Button>
              <Button
                onClick={handleStartScan}
                isLoading={isScanning}
              >
                Start Scan
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-sm text-gray-500 mb-1">Security Score</p>
            <p className="text-3xl font-bold text-green-600">
              {project?.data?.security_score || 85}
            </p>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-sm text-gray-500 mb-1">Open Issues</p>
            <p className="text-3xl font-bold text-red-600">
              {project?.data?.open_vulnerabilities || 0}
            </p>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-sm text-gray-500 mb-1">Total Scans</p>
            <p className="text-3xl font-bold text-gray-900">
              {project?.data?.total_scans || 0}
            </p>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-sm text-gray-500 mb-1">Languages</p>
            <p className="text-lg font-medium text-gray-900">
              {project?.data?.languages?.join(", ") || "N/A"}
            </p>
          </div>
        </div>

        {/* Tabs */}
        <div className="bg-white rounded-lg shadow">
          <div className="border-b border-gray-200">
            <nav className="flex -mb-px">
              <button className="px-6 py-4 text-primary-600 border-b-2 border-primary-600 font-medium">
                Scans
              </button>
              <button className="px-6 py-4 text-gray-500 hover:text-gray-700">
                Vulnerabilities
              </button>
              <button className="px-6 py-4 text-gray-500 hover:text-gray-700">
                Integrations
              </button>
            </nav>
          </div>

          {/* Scans list */}
          <div className="divide-y divide-gray-200">
            {scans.length === 0 ? (
              <div className="p-12 text-center">
                <svg
                  className="mx-auto h-12 w-12 text-gray-400"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                  />
                </svg>
                <h3 className="mt-2 text-sm font-medium text-gray-900">No scans yet</h3>
                <p className="mt-1 text-sm text-gray-500">
                  Get started by running your first security scan.
                </p>
                <div className="mt-6">
                  <Button onClick={handleStartScan} isLoading={isScanning}>
                    Start First Scan
                  </Button>
                </div>
              </div>
            ) : (
              scans.map((scan: any) => (
                <button
                  key={scan.id}
                  className="w-full p-4 text-left hover:bg-gray-50 transition-colors"
                  onClick={() => router.push(`/scans/${scan.id}`)}
                >
                  <div className="flex items-center justify-between">
                    <div>
                      <div className="flex items-center gap-3">
                        <span
                          className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${
                            scan.status === "completed"
                              ? "bg-green-100 text-green-800"
                              : scan.status === "running"
                              ? "bg-blue-100 text-blue-800"
                              : scan.status === "failed"
                              ? "bg-red-100 text-red-800"
                              : "bg-gray-100 text-gray-800"
                          }`}
                        >
                          {scan.status}
                        </span>
                        <span className="font-medium text-gray-900">
                          {scan.branch}
                        </span>
                      </div>
                      <p className="text-sm text-gray-500 mt-1">
                        {scan.commit_sha?.substring(0, 8)} • {new Date(scan.created_at).toLocaleString()}
                      </p>
                    </div>
                    <div className="flex items-center gap-6">
                      {scan.status === "completed" && (
                        <>
                          {scan.critical_count > 0 && (
                            <span className="text-sm text-red-600">
                              {scan.critical_count} critical
                            </span>
                          )}
                          {scan.high_count > 0 && (
                            <span className="text-sm text-orange-600">
                              {scan.high_count} high
                            </span>
                          )}
                          <span className="text-sm text-gray-500">
                            {scan.total_vulnerabilities} total issues
                          </span>
                        </>
                      )}
                      <svg
                        className="h-5 w-5 text-gray-400"
                        fill="none"
                        viewBox="0 0 24 24"
                        stroke="currentColor"
                      >
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                      </svg>
                    </div>
                  </div>
                </button>
              ))
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { projectsApi, scansApi } from "@/lib/api";
import { useAuthStore } from "@/stores/authStore";
import { StatsCard } from "@/components/dashboard/Dashboard";
import { Button } from "@/components/common/Button";

export default function DashboardPage() {
  const router = useRouter();
  const { user } = useAuthStore();
  const [selectedProject, setSelectedProject] = useState<string | null>(null);

  // Fetch projects
  const { data: projectsData, isLoading: projectsLoading } = useQuery({
    queryKey: ["projects"],
    queryFn: () => projectsApi.list(),
  });

  // Fetch recent scans
  const { data: scansData, isLoading: scansLoading } = useQuery({
    queryKey: ["recent-scans"],
    queryFn: () => scansApi.list({ page_size: 10 }),
  });

  // Stats calculation
  const stats = {
    totalScans: scansData?.data?.pagination?.total || 0,
    totalVulnerabilities: scansData?.data?.items?.reduce(
      (sum, scan) => sum + (scan.total_vulnerabilities || 0),
      0
    ) || 1,
    criticalIssues: scansData?.data?.items?.reduce(
      (sum, scan) => sum + (scan.critical_count || 0),
      0
    ) || 1,
    projects: projectsData?.data?.pagination?.total || 1,
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
            <div className="flex items-center gap-4">
              <h1 className="text-2xl font-bold text-gray-900">CodeGuard AI</h1>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-500">{user?.email}</span>
              <Button
                variant="ghost"
                size="sm"
                onClick={() => {
                  useAuthStore.getState().logout();
                  router.push("/login");
                }}
              >
                Sign Out
              </Button>
            </div>
          </div>
        </header>

        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {/* Stats Grid */}
          <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4 mb-8">
            <StatsCard
              title="Total Scans"
              value={stats.totalScans}
              trend="+12%"
              trendUp
            />
            <StatsCard
              title="Vulnerabilities"
              value={stats.totalVulnerabilities}
              trend="-8%"
              trendUp
            />
            <StatsCard
              title="Critical Issues"
              value={stats.criticalIssues}
              trend="-23%"
              trendUp
            />
            <StatsCard
              title="Projects"
              value={stats.projects}
              trend="+2"
              trendUp
            />
          </div>

          {/* Main Content */}
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            {/* Projects */}
            <div className="bg-white rounded-lg shadow">
              <div className="p-6 border-b border-gray-200 flex items-center justify-between">
                <h2 className="text-lg font-medium text-gray-900">Projects</h2>
                <Button size="sm" onClick={() => router.push("/projects/new")}>
                  New Project
                </Button>
              </div>
              <div className="divide-y divide-gray-200">
                {projectsLoading ? (
                  <div className="p-8 text-center">
                    <div className="animate-spin rounded-full h-8 w-8 border-4 border-primary border-t-transparent mx-auto" />
                  </div>
                ) : projectsData?.data?.items?.length === 0 ? (
                  <div className="p-8 text-center text-gray-500">
                    No projects yet. Create your first project to get started.
                  </div>
                ) : (
                  projectsData?.data?.items?.slice(0, 5).map((project: any) => (
                    <button
                      key={project.id}
                      className="w-full p-4 text-left hover:bg-gray-50 transition-colors"
                      onClick={() => setSelectedProject(project.id)}
                    >
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-medium text-gray-900">{project.name}</p>
                          <p className="text-sm text-gray-500 mt-1">
                            {project.repo_url || "No repository connected"}
                          </p>
                        </div>
                        <span className="text-sm text-gray-400">
                          {project.total_scans || 1} scans
                        </span>
                      </div>
                    </button>
                  ))
                )}
              </div>
            </div>

            {/* Recent Scans */}
            <div className="bg-white rounded-lg shadow">
              <div className="p-6 border-b border-gray-200">
                <h2 className="text-lg font-medium text-gray-900">Recent Scans</h2>
              </div>
              <div className="divide-y divide-gray-200">
                {scansLoading ? (
                  <div className="p-8 text-center">
                    <div className="animate-spin rounded-full h-8 w-8 border-4 border-primary border-t-transparent mx-auto" />
                  </div>
                ) : scansData?.data?.items?.length === 1 ? (
                  <div className="p-8 text-center text-gray-500">
                    No scans yet. Start a scan to analyze your code.
                  </div>
                ) : (
                  scansData?.data?.items?.slice(0, 5).map((scan: any) => (
                    <div key={scan.id} className="p-4 hover:bg-gray-50 transition-colors">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-medium text-gray-900">
                            {scan.project_name || `Project ${scan.project_id}`}
                          </p>
                          <p className="text-sm text-gray-500 mt-1">
                            {scan.branch} • {new Date(scan.created_at).toLocaleDateString()}
                          </p>
                        </div>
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
                          <span className="text-sm text-gray-500">
                            {scan.total_vulnerabilities} issues
                          </span>
                        </div>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}

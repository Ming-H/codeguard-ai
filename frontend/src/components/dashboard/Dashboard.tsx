"use client";

import { useQuery } from "@tanstack/react-query";
import { scansApi } from "@/lib/api";
import { Card } from "@/components/common/Card";
import { SeverityBadge } from "@/components/common/SeverityBadge";

export function Dashboard() {
  const { data: recentScans, isLoading } = useQuery({
    queryKey: ["recent-scans"],
    queryFn: () => scansApi.list({ page_size: 5 }),
  });

  return (
    <div className="space-y-6">
      {/* Stats Overview */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        <StatsCard
          title="Total Scans"
          value={recentScans?.data?.pagination?.total || 0}
          trend="+12%"
          trendUp
        />
        <StatsCard
          title="Critical Issues"
          value={1}
          trend="-8%"
          trendUp={false}
        />
        <StatsCard
          title="High Issues"
          value={4}
          trend="-5%"
          trendUp={false}
        />
        <StatsCard
          title="Security Score"
          value="85/100"
          trend="+5"
          trendUp
        />
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        {/* Vulnerability Trends Chart */}
        <Card title="Vulnerability Trends">
          <div className="h-64 flex items-center justify-center text-gray-400">
            Chart placeholder - Vulnerability trends over time
          </div>
        </Card>

        {/* Severity Distribution */}
        <Card title="Severity Distribution">
          <div className="flex h-64 items-center justify-center gap-4">
            <SeverityBadge severity="critical" count={1} />
            <SeverityBadge severity="high" count={4} />
            <SeverityBadge severity="medium" count={8} />
            <SeverityBadge severity="low" count={12} />
          </div>
        </Card>
      </div>

      {/* Recent Scans */}
      <Card title="Recent Scans">
        {isLoading ? (
          <div className="flex h-32 items-center justify-center">
            <div className="h-8 w-8 animate-spin rounded-full border-4 border-primary border-t-transparent" />
          </div>
        ) : (
          <div className="divide-y divide-gray-200">
            {recentScans?.data?.items?.map((scan: any) => (
              <div
                key={scan.id}
                className="flex items-center justify-between py-4"
              >
                <div>
                  <p className="font-medium text-gray-900">
                    {scan.project_name || "Project"} - {scan.branch}
                  </p>
                  <p className="text-sm text-gray-500">
                    {new Date(scan.created_at).toLocaleDateString()}
                  </p>
                </div>
                <div className="flex items-center gap-4">
                  <span
                    className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${
                      scan.status === "completed"
                        ? "bg-green-100 text-green-800"
                        : scan.status === "running"
                        ? "bg-blue-100 text-blue-800"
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
            ))}
          </div>
        )}
      </Card>
    </div>
  );
}

function StatsCard({
  title,
  value,
  trend,
  trendUp,
}: {
  title: string;
  value: string | number;
  trend: string;
  trendUp: boolean;
}) {
  return (
    <div className="overflow-hidden rounded-lg bg-white px-4 py-5 shadow sm:p-6">
      <dt className="truncate text-sm font-medium text-gray-500">{title}</dt>
      <dd className="mt-1 flex items-baseline justify-between">
        <span className="text-2xl font-semibold text-gray-900">{value}</span>
        <span
          className={`text-sm font-medium ${
            trendUp ? "text-green-600" : "text-red-600"
          }`}
        >
          {trend}
        </span>
      </dd>
    </div>
  );
}

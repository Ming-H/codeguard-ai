import axios from "axios";
import { useAuthStore } from "@/stores/authStore";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Request interceptor to add auth token
api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      useAuthStore.getState().logout();
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authApi = {
  login: (email: string, password: string) =>
    api.post("/api/v1/auth/login", { email, password }),

  register: (data: { email: string; name: string; password: string }) =>
    api.post("/api/v1/auth/register", data),

  refreshToken: (refreshToken: string) =>
    api.post("/api/v1/auth/refresh", { refreshToken }),

  getGitHubOAuthUrl: () =>
    api.get("/api/v1/auth/oauth/github"),
};

// Projects API
export const projectsApi = {
  list: (params?: { org_id?: string; page?: number; page_size?: number }) =>
    api.get("/api/v1/projects", { params }),

  get: (projectId: string) =>
    api.get(`/api/v1/projects/${projectId}`),

  create: (data: { org_id: string; name: string; description?: string }) =>
    api.post("/api/v1/projects", data),

  update: (projectId: string, data: { name?: string; description?: string }) =>
    api.put(`/api/v1/projects/${projectId}`, data),

  delete: (projectId: string) =>
    api.delete(`/api/v1/projects/${projectId}`),

  connectRepository: (projectId: string, data: { provider: string; repo_url: string }) =>
    api.post(`/api/v1/projects/${projectId}/repository`, data),
};

// Scans API
export const scansApi = {
  create: (data: {
    project_id: string;
    scan_type?: string;
    branch?: string;
    commit_sha?: string;
    base_commit?: string;
  }) => api.post("/api/v1/scans", data),

  get: (scanId: string) => api.get(`/api/v1/scans/${scanId}`),

  getResults: (
    scanId: string,
    params?: { severity?: string; status?: string; page?: number; page_size?: number }
  ) => api.get(`/api/v1/scans/${scanId}/results`, { params }),

  getSummary: (scanId: string) =>
    api.get(`/api/v1/scans/${scanId}/summary`),

  cancel: (scanId: string) =>
    api.delete(`/api/v1/scans/${scanId}`),
};

// Vulnerabilities API
export const vulnerabilitiesApi = {
  get: (vulnId: string) =>
    api.get(`/api/v1/vulnerabilities/${vulnId}`),

  analyze: (vulnId: string) =>
    api.post(`/api/v1/vulnerabilities/${vulnId}/analyze`),

  getFixes: (vulnId: string) =>
    api.get(`/api/v1/vulnerabilities/${vulnId}/fixes`),

  updateStatus: (vulnId: string, status: string, assignedTo?: string) =>
    api.put(`/api/v1/vulnerabilities/${vulnId}/status`, { new_status: status, assigned_to: assignedTo }),
};

// Rules API
export const rulesApi = {
  list: (params?: { language?: string; severity?: string; category?: string }) =>
    api.get("/api/v1/rules", { params }),

  get: (ruleId: string) =>
    api.get(`/api/v1/rules/${ruleId}`),

  getCategories: () =>
    api.get("/api/v1/rules/categories"),

  getLanguages: () =>
    api.get("/api/v1/rules/languages"),
};

// Organizations API
export const organizationsApi = {
  list: () =>
    api.get("/api/v1/organizations"),

  get: (orgId: string) =>
    api.get(`/api/v1/organizations/${orgId}`),

  create: (data: { name: string; slug: string }) =>
    api.post("/api/v1/organizations", data),

  delete: (orgId: string) =>
    api.delete(`/api/v1/organizations/${orgId}`),

  listMembers: (orgId: string) =>
    api.get(`/api/v1/organizations/${orgId}/members`),

  addMember: (orgId: string, data: { user_email: string; role?: string }) =>
    api.post(`/api/v1/organizations/${orgId}/members`, data),

  removeMember: (orgId: string, memberId: string) =>
    api.delete(`/api/v1/organizations/${orgId}/members/${memberId}`),
};

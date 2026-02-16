import type { DashboardStats, HealthResponse, LoginResponse } from "./types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

async function parseJsonOrThrow<T>(response: Response, fallbackMessage: string): Promise<T> {
  if (!response.ok) {
    throw new Error(`${fallbackMessage} (${response.status})`);
  }
  return response.json() as Promise<T>;
}

export async function fetchHealth(): Promise<HealthResponse> {
  const response = await fetch(`${API_BASE}/health/`);
  return parseJsonOrThrow<HealthResponse>(response, "Failed to check API health");
}

export async function fetchDashboard(token: string): Promise<DashboardStats> {
  const response = await fetch(`${API_BASE}/dashboard/`, {
    headers: { Authorization: `Token ${token}` }
  });
  return parseJsonOrThrow<DashboardStats>(response, "Failed to fetch dashboard");
}

export async function login(username: string, password: string): Promise<LoginResponse> {
  const response = await fetch(`${API_BASE}/login/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password })
  });
  return parseJsonOrThrow<LoginResponse>(response, "Invalid credentials or backend unavailable");
}

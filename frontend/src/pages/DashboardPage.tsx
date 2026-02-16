import { useEffect, useMemo, useState } from "react";
import { LoginForm } from "../components/LoginForm";
import { StatCard } from "../components/StatCard";
import { fetchDashboard, fetchHealth, login } from "../lib/api";
import type { DashboardStats, HealthResponse } from "../lib/types";

const defaultStats: DashboardStats = {
  users: 0,
  courses: 0,
  enrollments: 0,
  attendance_total: 0,
  announcements: 0,
  messages: 0,
  fees_due: 0,
  scholarships_approved: 0
};

const STORAGE_KEY = "sc360_auth_token";

export function DashboardPage() {
  const [token, setToken] = useState<string | null>(() => localStorage.getItem(STORAGE_KEY));
  const [stats, setStats] = useState<DashboardStats>(defaultStats);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [health, setHealth] = useState<HealthResponse | null>(null);

  const statItems = useMemo<[string, number][]>(
    () => [
      ["Users", stats.users],
      ["Courses", stats.courses],
      ["Enrollments", stats.enrollments],
      ["Attendance", stats.attendance_total],
      ["Announcements", stats.announcements],
      ["Messages", stats.messages],
      ["Fees Due", stats.fees_due],
      ["Approved Scholarships", stats.scholarships_approved]
    ],
    [stats]
  );

  useEffect(() => {
    fetchHealth()
      .then(setHealth)
      .catch(() => setHealth({ status: "unreachable", service: "smart-campus-360-api" }));
  }, []);

  useEffect(() => {
    if (!token) {
      return;
    }

    setLoading(true);
    fetchDashboard(token)
      .then(setStats)
      .catch((dashboardError) => setError((dashboardError as Error).message))
      .finally(() => setLoading(false));
  }, [token]);

  const handleLogin = async (username: string, password: string) => {
    setError(null);
    setLoading(true);
    try {
      const result = await login(username, password);
      localStorage.setItem(STORAGE_KEY, result.token);
      setToken(result.token);
    } catch (loginError) {
      setError((loginError as Error).message);
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem(STORAGE_KEY);
    setToken(null);
    setStats(defaultStats);
  };

  return (
    <section>
      <h2>Project Overview</h2>
      <p>
        Smart Campus 360 centralizes academic operations, administration, communication,
        finance, and reporting into one scalable platform.
      </p>

      <p className="health">
        API health: <strong>{health?.status ?? "checking"}</strong>
      </p>

      {!token ? <LoginForm onLogin={handleLogin} loading={loading} /> : null}
      {token ? (
        <button type="button" className="logout" onClick={logout}>
          Logout
        </button>
      ) : null}

      {error ? <p className="error">{error}</p> : null}

      <div className="cards">
        {statItems.map(([title, value]) => (
          <StatCard key={title} title={title} value={value} />
        ))}
      </div>
      {!token ? <p className="hint">Sign in to pull live backend stats.</p> : null}
    </section>
  );
}

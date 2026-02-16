export type Role = "admin" | "teacher" | "student";

export type DashboardStats = {
  users: number;
  courses: number;
  enrollments: number;
  attendance_total: number;
  announcements: number;
  messages: number;
  fees_due: number;
  scholarships_approved: number;
};

export type LoginResponse = {
  token: string;
  role: Role;
  user_id: number;
  username: string;
};

export type HealthResponse = {
  status: string;
  service: string;
};

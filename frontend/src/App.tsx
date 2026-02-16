import { Link, Route, Routes } from "react-router-dom";
import { DashboardPage } from "./pages/DashboardPage";
import { ModulesPage } from "./pages/ModulesPage";
import { useMemo, useState } from "react";

export function App() {
  const [darkMode, setDarkMode] = useState(false);
  const appClass = useMemo(() => (darkMode ? "app dark" : "app"), [darkMode]);

  return (
    <div className={appClass}>
      <header>
        <h1>Smart Campus 360</h1>
        <p>An Integrated Web-Based Campus Management System</p>
        <nav>
          <Link to="/">Overview</Link>
          <Link to="/modules">Modules</Link>
          <button onClick={() => setDarkMode(!darkMode)} type="button">
            {darkMode ? "Light Mode" : "Dark Mode"}
          </button>
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<DashboardPage />} />
          <Route path="/modules" element={<ModulesPage />} />
        </Routes>
      </main>
      <footer>
        <small>Smart Campus 360 v2 • Role-based • API-first • Docker-ready</small>
      </footer>
    </div>
  );
}

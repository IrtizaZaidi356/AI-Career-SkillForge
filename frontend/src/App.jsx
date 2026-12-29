
import { useEffect, useState } from "react";
import "./App.css";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [apiStatus, setApiStatus] = useState("Checking...");
  const [apiMessage, setApiMessage] = useState(
    "Connecting to backend..."
  );

  useEffect(() => {
    let active = true;

    async function checkBackend() {
      try {
        const response = await fetch(
          `${API_BASE_URL}/api/health`
        );

        if (!response.ok) {
          throw new Error("Backend request failed");
        }

        const data = await response.json();

        if (active) {
          setApiStatus("Connected");
          setApiMessage(data.message || data.application);
        }
      } catch {
        if (active) {
          setApiStatus("Unavailable");
          setApiMessage(
            "Start the FastAPI backend to connect."
          );
        }
      }
    }

    checkBackend();

    return () => {
      active = false;
    };
  }, []);

  const modules = [
    {
      number: "01",
      title: "Skill Practice Lab",
      description:
        "Practice Python, SQL, Data Analysis and development skills.",
      status: "Coming in Phase 3",
    },
    {
      number: "02",
      title: "AI Learning Coach",
      description:
        "Learn concepts and receive AI-powered coding guidance.",
      status: "Coming in Phase 4",
    },
    {
      number: "03",
      title: "GitHub Portfolio",
      description:
        "Document projects and build a professional developer portfolio.",
      status: "Coming in Phase 5",
    },
    {
      number: "04",
      title: "Career Studio",
      description:
        "Prepare LinkedIn posts and improve your professional resume.",
      status: "Coming in Phase 6–7",
    },
  ];

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">SF</div>
          <div>
            <h2>SkillForge</h2>
            <span>AI Career Platform</span>
          </div>
        </div>

        <nav className="navigation">
          <div className="nav-item active">Overview</div>
          <div className="nav-item">Skill Practice</div>
          <div className="nav-item">AI Learning Coach</div>
          <div className="nav-item">GitHub Portfolio</div>
          <div className="nav-item">LinkedIn Studio</div>
          <div className="nav-item">Resume Builder</div>
          <div className="nav-item">Analytics</div>
        </nav>

        <div className="sidebar-footer">
          <span className="online-dot"></span>
          Local Development
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="eyebrow">
              PERSONAL DEVELOPMENT WORKSPACE
            </span>
            <h1>Welcome to SkillForge</h1>
            <p>
              Learn, build, practice and grow your technology career.
            </p>
          </div>

          <div className="version-tag">
            VERSION 0.1.0
          </div>
        </header>

        <section className="hero">
          <div>
            <span className="hero-label">
              YOUR AI-POWERED LEARNING JOURNEY
            </span>

            <h2>
              Turn your skills into
              <span> real-world projects.</span>
            </h2>

            <p>
              A personal workspace to improve your programming,
              build projects and strengthen your professional portfolio.
            </p>

            <div className="hero-note">
              <span className="online-dot"></span>
              Zero-cost, local-first development
            </div>
          </div>
        </section>

        <section className="section-heading">
          <div>
            <h2>Your Learning Workspace</h2>
            <p>Application modules and development roadmap.</p>
          </div>
        </section>

        <section className="module-grid">
          {modules.map((module) => (
            <article className="module-card" key={module.number}>
              <span className="module-number">
                {module.number}
              </span>
              <h3>{module.title}</h3>
              <p>{module.description}</p>
              <span className="module-status">
                {module.status}
              </span>
            </article>
          ))}
        </section>

        <section className="connection-panel">
          <div>
            <h3>System Connections</h3>
            <p>Local backend connectivity</p>
          </div>

          <div className="connection-status">
            <span
              className={`status-dot ${
                apiStatus === "Connected"
                  ? "success"
                  : apiStatus === "Unavailable"
                    ? "error"
                    : "pending"
              }`}
            ></span>

            <div>
              <strong>{apiStatus}</strong>
              <span>{apiMessage}</span>
            </div>
          </div>
        </section>

        <footer className="footer">
          AI Career & SkillForge · Built for continuous learning
        </footer>
      </main>
    </div>
  );
}

export default App;

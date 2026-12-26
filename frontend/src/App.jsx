import React, { useState } from "react";

import {
  Routes,
  Route,
  Navigate
} from "react-router-dom";

import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";

// Pages
import Dashboard from "./pages/Dashboard";
import LiveMatches from "./pages/LiveMatches";
import Rankings from "./pages/Rankings";
import MatchHistory from "./pages/MatchHistory";
import PlayerStats from "./pages/PlayerStats";
import AdminDashboard from "./pages/AdminDashboard";
import MatchDetails from "./pages/MatchDetails";
import "./App.css";

function App() {

  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (

    <div className="app-container">

      <Sidebar
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
      />

      <div className="main-container">

        <Navbar
          onMenuClick={() => setSidebarOpen(!sidebarOpen)}
        />

        <main className="page-content">

          <Routes>

            <Route
              path="/"
              element={<Navigate to="/dashboard" replace />}
            />

            <Route
              path="/dashboard"
              element={<Dashboard />}
            />

            <Route
              path="/live-matches"
              element={<LiveMatches />}
            />

            <Route
              path="/match-details/:matchId"
              element={<MatchDetails />}
            />

            <Route
              path="/predictions"
              element={
                <h2>AI Match Predictions Coming Soon</h2>
              }
            />

            <Route
              path="/rankings"
              element={<Rankings />}
            />

            <Route
              path="/history"
              element={<MatchHistory />}
            />

            <Route
              path="/player-stats"
              element={<PlayerStats />}
            />

            <Route
              path="/admin"
              element={<AdminDashboard />}
            />

            <Route
              path="/chatbot"
              element={
                <h2>AI Cricket Assistant Coming Soon</h2>
              }
            />

            <Route
              path="/settings"
              element={<h2>Settings</h2>}
            />

            <Route
              path="/help"
              element={<h2>Help & Support</h2>}
            />

            <Route
              path="*"
              element={<h2>404 - Page Not Found</h2>}
            />

          </Routes>

        </main>

      </div>

    </div>

  );
}

export default App;
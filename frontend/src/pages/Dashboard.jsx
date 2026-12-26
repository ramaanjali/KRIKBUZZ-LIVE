import React, { useEffect, useState, useCallback } from "react";
import axios from "axios";

import {
  Radio,
  Trophy,
  Users,
  Activity,
  ArrowRight,
  CalendarDays,
  Target,
  TrendingUp,
  CircleDot,
  RefreshCw,
  Clock,
  AlertCircle
} from "lucide-react";

import { Link } from "react-router-dom";

import "../styles/Dashboard.css";

// ==========================================
// KRIKBUZZ LIVE - DASHBOARD
// ==========================================

function Dashboard() {

  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [lastUpdated, setLastUpdated] = useState(null);

  // ==========================================
  // FETCH MATCHES FROM FASTAPI
  // ==========================================

  const fetchMatches = useCallback(async () => {

    try {

      setLoading(true);
      setError("");

      const response = await axios.get(
        "http://127.0.0.1:8000/api/matches/",
        {
          timeout: 10000
        }
      );

      const data = response.data;
      console.log("API RESPONSE:", response.data);

      setMatches(Array.isArray(data) ? data : []);
      setLastUpdated(new Date());

    } catch (err) {

      console.error("Match fetching error:", err);

      if (err.code === "ECONNABORTED") {

        setError("Server connection timed out. Please try again.");

      } else if (err.response) {

        setError(
          `Server error: ${err.response.status}. Please check the backend.`
        );

      } else {

        setError(
          "Unable to connect to cricket server. Please start the backend."
        );

      }

    } finally {

      setLoading(false);

    }

  }, []);

  // ==========================================
  // INITIAL LOAD + AUTO REFRESH
  // ==========================================

  useEffect(() => {

    fetchMatches();

    const interval = setInterval(() => {
      fetchMatches();
    }, 30000);

    return () => clearInterval(interval);

  }, [fetchMatches]);

  // ==========================================
  // MATCH CATEGORIES
  // ==========================================

  const liveMatches = matches.filter(
    (match) =>
      String(match.status).toLowerCase() === "live"
  );

  const upcomingMatches = matches.filter(
    (match) =>
      String(match.status).toLowerCase() === "scheduled"
  );

  const completedMatches = matches.filter(
    (match) =>
      String(match.status).toLowerCase() === "completed"
  );

  // ==========================================
  // FORMAT MATCH SCORE
  // ==========================================

  const getScore = (match) => {

    return `${match.runs ?? 0}/${match.wickets ?? 0}`;

  };

  const getOvers = (match) => {

    return `${match.current_over ?? 0}.${match.current_ball ?? 0}`;

  };

  // ==========================================
  // DASHBOARD UI
  // ==========================================

  return (

    <div className="dashboard">

      {/* ================================== */}
      {/* DASHBOARD HEADER */}
      {/* ================================== */}

      <div className="dashboard-header">

        <div>

          <p className="dashboard-subtitle">
            CRICKET OVERVIEW
          </p>

          <h1>
            Cricket Dashboard
          </h1>

          <p className="dashboard-description">
            Welcome to KRIKBUZZ LIVE.
            Follow matches, scores and cricket updates.
          </p>

          {lastUpdated && (

            <span className="last-updated">
              <Clock size={14} />
              Last updated: {lastUpdated.toLocaleTimeString()}
            </span>

          )}

        </div>

        <button
          className="refresh-button"
          onClick={fetchMatches}
          disabled={loading}
        >

          <RefreshCw
            size={17}
            className={loading ? "refresh-spinning" : ""}
          />

          {loading ? "Refreshing..." : "Refresh"}

        </button>

      </div>


      {/* ================================== */}
      {/* STATISTICS CARDS */}
      {/* ================================== */}

      <div className="stats-grid">

        {/* LIVE MATCHES */}

        <div className="stat-card">

          <div className="stat-icon live-icon">
            <Radio size={23} />
          </div>

          <div>

            <p>Live Matches</p>

            <h2>{liveMatches.length}</h2>

            <span className="stat-description">
              Currently playing
            </span>

          </div>

        </div>


        {/* UPCOMING MATCHES */}

        <div className="stat-card">

          <div className="stat-icon upcoming-icon">
            <CalendarDays size={23} />
          </div>

          <div>

            <p>Upcoming Matches</p>

            <h2>{upcomingMatches.length}</h2>

            <span className="stat-description">
              Scheduled matches
            </span>

          </div>

        </div>


        {/* COMPLETED MATCHES */}

        <div className="stat-card">

          <div className="stat-icon completed-icon">
            <Trophy size={23} />
          </div>

          <div>

            <p>Completed Matches</p>

            <h2>{completedMatches.length}</h2>

            <span className="stat-description">
              Finished matches
            </span>

          </div>

        </div>


        {/* TOTAL MATCHES */}

        <div className="stat-card">

          <div className="stat-icon total-icon">
            <Activity size={23} />
          </div>

          <div>

            <p>Total Matches</p>

            <h2>{matches.length}</h2>

            <span className="stat-description">
              All match records
            </span>

          </div>

        </div>

      </div>


      {/* ================================== */}
      {/* LIVE MATCHES */}
      {/* ================================== */}

      <section className="dashboard-section">

        <div className="section-header">

          <div>

            <h2>
              <span className="live-dot"></span>
              Live Matches
            </h2>

            <p>Currently running cricket matches</p>

          </div>

          <Link to="/live-matches" className="view-all">

            View All
            <ArrowRight size={16} />

          </Link>

        </div>


        {/* LOADING */}

        {loading ? (

          <div className="empty-state">

            <RefreshCw size={28} className="refresh-spinning" />

            <h3>Loading Matches...</h3>

            <p>Please wait while we fetch cricket updates.</p>

          </div>

        ) : error ? (

          /* ERROR */

          <div className="empty-state error-state">

            <AlertCircle size={35} />

            <h3>Connection Error</h3>

            <p>{error}</p>

            <button
              className="refresh-button"
              onClick={fetchMatches}
            >
              <RefreshCw size={16} />
              Try Again
            </button>

          </div>

        ) : liveMatches.length === 0 ? (

          /* NO LIVE MATCHES */

          <div className="empty-state">

            <Radio size={35} />

            <h3>No Live Matches</h3>

            <p>
              Live cricket matches will appear here.
            </p>

          </div>

        ) : (

          /* LIVE MATCH CARDS */

          <div className="matches-grid">

            {liveMatches.map((match) => (

              <div
                className="match-card"
                key={match.id}
              >

                <div className="match-card-header">

                  <span className="match-live-badge">
                    ● LIVE
                  </span>

                  <span>
                    Match #{match.id}
                  </span>

                </div>


                {/* TEAMS */}

                <div className="teams-container">

                  <div className="team">

                    <div className="team-logo">
                      {match.team_a?.charAt(0) || "A"}
                    </div>

                    <h3>{match.team_a || "Team A"}</h3>

                  </div>


                  <span className="versus">
                    VS
                  </span>


                  <div className="team">

                    <div className="team-logo">
                      {match.team_b?.charAt(0) || "B"}
                    </div>

                    <h3>{match.team_b || "Team B"}</h3>

                  </div>

                </div>


                {/* SCORE */}

                <div className="match-score">

                  <div>

                    <span>Current Score</span>

                    <h2>{getScore(match)}</h2>

                  </div>

                  <div className="overs">

                    <span>Overs</span>

                    <h3>{getOvers(match)}</h3>

                  </div>

                </div>


                {/* MATCH FOOTER */}

                <div className="match-footer">

                  <span>
                    Innings {match.current_innings ?? 1}
                  </span>

                  <span className="live-text">
                    LIVE NOW
                  </span>

                </div>

              </div>

            ))}

          </div>

        )}

      </section>


      {/* ================================== */}
      {/* UPCOMING + RECENT RESULTS */}
      {/* ================================== */}

      <div className="bottom-grid">


        {/* UPCOMING MATCHES */}

        <section className="dashboard-section">

          <div className="section-header">

            <div>

              <h2>
                <CalendarDays size={20} />
                Upcoming Matches
              </h2>

              <p>Scheduled cricket matches</p>

            </div>

            <Link to="/live-matches" className="view-all">
              View All
              <ArrowRight size={16} />
            </Link>

          </div>


          {loading ? (

            <div className="small-empty">
              Loading upcoming matches...
            </div>

          ) : upcomingMatches.length === 0 ? (

            <div className="small-empty">
              No upcoming matches available.
            </div>

          ) : (

            upcomingMatches.slice(0, 5).map((match) => (

              <div
                className="list-match-card"
                key={match.id}
              >

                <div className="list-match-icon">
                  <Target size={20} />
                </div>

                <div className="list-match-details">

                  <h4>
                    {match.team_a} vs {match.team_b}
                  </h4>

                  <p>
                    Match #{match.id}
                  </p>

                </div>

                <span className="scheduled-badge">
                  Scheduled
                </span>

              </div>

            ))

          )}

        </section>


        {/* RECENT RESULTS */}

        <section className="dashboard-section">

          <div className="section-header">

            <div>

              <h2>
                <Trophy size={20} />
                Recent Results
              </h2>

              <p>Recently completed matches</p>

            </div>

            <Link to="/history" className="view-all">
              View All
              <ArrowRight size={16} />
            </Link>

          </div>


          {loading ? (

            <div className="small-empty">
              Loading results...
            </div>

          ) : completedMatches.length === 0 ? (

            <div className="small-empty">
              No completed matches available.
            </div>

          ) : (

            completedMatches.slice(0, 5).map((match) => (

              <div
                className="list-match-card"
                key={match.id}
              >

                <div className="list-match-icon result-icon">
                  <Trophy size={20} />
                </div>

                <div className="list-match-details">

                  <h4>
                    {match.team_a} vs {match.team_b}
                  </h4>

                  <p>
                    Match #{match.id}
                  </p>

                </div>

                <span className="completed-badge">
                  Completed
                </span>

              </div>

            ))

          )}

        </section>

      </div>


      {/* ================================== */}
      {/* QUICK ACCESS */}
      {/* ================================== */}

      <section className="quick-access-section">

        <div className="section-header">

          <div>

            <h2>Quick Access</h2>

            <p>Explore cricket features</p>

          </div>

        </div>


        <div className="quick-access-grid">


          {/* AI PREDICTIONS */}

          <Link to="/predictions" className="quick-card">

            <TrendingUp size={24} />

            <h3>AI Predictions</h3>

            <p>Explore match predictions</p>

            <ArrowRight size={18} />

          </Link>


          {/* TEAM RANKINGS */}

          <Link to="/rankings" className="quick-card">

            <Trophy size={24} />

            <h3>Team Rankings</h3>

            <p>Explore team rankings</p>

            <ArrowRight size={18} />

          </Link>


          {/* PLAYER STATISTICS */}

          <Link to="/player-stats" className="quick-card">

            <Users size={24} />

            <h3>Player Statistics</h3>

            <p>Explore player performance</p>

            <ArrowRight size={18} />

          </Link>


          {/* AI ASSISTANT */}

          <Link to="/chatbot" className="quick-card">

            <CircleDot size={24} />

            <h3>AI Cricket Assistant</h3>

            <p>Ask cricket questions</p>

            <ArrowRight size={18} />

          </Link>


        </div>

      </section>


      {/* ================================== */}
      {/* FOOTER */}
      {/* ================================== */}

      <footer className="dashboard-footer">

        <p>
          © 2026 KRIKBUZZ LIVE. All Rights Reserved.
        </p>

        <span>
          Made for Cricket Fans 🏏
        </span>

      </footer>

    </div>

  );

}

export default Dashboard;
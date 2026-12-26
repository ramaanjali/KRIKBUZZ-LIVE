import React, { useEffect, useState } from "react";
import axios from "axios";

import {
  History,
  Trophy,
  RefreshCw,
  CalendarDays,
  Search,
  AlertCircle
} from "lucide-react";

import "../styles/Matches.css";

function MatchHistory() {

  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");

  // Fetch completed matches

  const fetchHistory = async () => {

    try {

      setLoading(true);
      setError("");

      const response = await axios.get(
        "http://127.0.0.1:8000/api/matches/"
      );

      const data = Array.isArray(response.data)
        ? response.data
        : [];

      setMatches(
        data.filter(
          (match) =>
            String(match.status).toLowerCase() === "completed"
        )
      );

    } catch (err) {

      console.error("Match history error:", err);

      setError("Unable to load match history. Check backend connection.");

    } finally {

      setLoading(false);

    }

  };

  useEffect(() => {
    fetchHistory();
  }, []);

  // Search matches

  const filteredMatches = matches.filter((match) => {

    const teamA = match.team_a || "";
    const teamB = match.team_b || "";

    const searchText = search.toLowerCase();

    return (
      teamA.toLowerCase().includes(searchText) ||
      teamB.toLowerCase().includes(searchText) ||
      String(match.id).includes(searchText)
    );

  });

  return (

    <div className="dashboard">

      {/* HEADER */}

      <div className="dashboard-header">

        <div>

          <p className="dashboard-subtitle">
            CRICKET ARCHIVE
          </p>

          <h1>
            <History size={27} style={{ verticalAlign: "middle" }} />
            {" "}Match History
          </h1>

          <p className="dashboard-description">
            Explore previously completed cricket matches.
          </p>

        </div>

        <button
          className="refresh-button"
          onClick={fetchHistory}
          disabled={loading}
        >
          <RefreshCw size={17} />
          Refresh
        </button>

      </div>


      {/* STATISTICS */}

      <div className="stats-grid">

        <div className="stat-card">

          <div className="stat-icon completed-icon">
            <Trophy size={23} />
          </div>

          <div>
            <p>Completed Matches</p>
            <h2>{matches.length}</h2>
            <span className="stat-description">
              Total finished matches
            </span>
          </div>

        </div>

        <div className="stat-card">

          <div className="stat-icon upcoming-icon">
            <CalendarDays size={23} />
          </div>

          <div>
            <p>Search Results</p>
            <h2>{filteredMatches.length}</h2>
            <span className="stat-description">
              Matches found
            </span>
          </div>

        </div>

      </div>


      {/* SEARCH */}

      <section className="dashboard-section">

        <div className="section-header">

          <div>
            <h2>Completed Matches</h2>
            <p>Search previous cricket matches</p>
          </div>

        </div>

        <div style={{
          display: "flex",
          alignItems: "center",
          gap: "12px",
          background: "#102017",
          border: "1px solid #304638",
          padding: "12px 16px",
          borderRadius: "9px",
          marginBottom: "20px"
        }}>

          <Search size={19} color="#00d084" />

          <input
            type="text"
            placeholder="Search team name or match ID..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            style={{
              background: "transparent",
              border: "none",
              outline: "none",
              color: "white",
              width: "100%",
              fontSize: "13px"
            }}
          />

        </div>


        {/* LOADING */}

        {loading ? (

          <div className="empty-state">
            <RefreshCw size={28} />
            <h3>Loading Match History...</h3>
          </div>

        ) : error ? (

          <div className="empty-state error-state">

            <AlertCircle size={35} />

            <h3>Unable to Load History</h3>

            <p>{error}</p>

          </div>

        ) : filteredMatches.length === 0 ? (

          <div className="empty-state">

            <History size={35} />

            <h3>No Match History Found</h3>

            <p>
              Completed matches will appear here.
            </p>

          </div>

        ) : (

          <div className="matches-grid">

            {filteredMatches.map((match) => (

              <div
                className="match-card"
                key={match.id}
              >

                <div className="match-card-header">

                  <span style={{ color: "#00d084" }}>
                    <Trophy
                      size={15}
                      style={{ verticalAlign: "middle" }}
                    />
                    {" "}COMPLETED
                  </span>

                  <span>
                    Match #{match.id}
                  </span>

                </div>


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


                <div className="match-score">

                  <div>

                    <span>Final Score</span>

                    <h2>
                      {match.runs ?? 0}/{match.wickets ?? 0}
                    </h2>

                  </div>

                  <div className="overs">

                    <span>Overs</span>

                    <h3>
                      {match.current_over ?? 0}.
                      {match.current_ball ?? 0}
                    </h3>

                  </div>

                </div>


                <div className="match-footer">

                  <span>
                    Match ID: {match.id}
                  </span>

                  <span className="live-text">
                    FINISHED
                  </span>

                </div>

              </div>

            ))}

          </div>

        )}

      </section>

    </div>

  );

}

export default MatchHistory;
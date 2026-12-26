import React, { useEffect, useState } from "react";
import axios from "axios";
import { Radio, RefreshCw } from "lucide-react";

import "../styles/Matches.css";

function LiveMatches() {

  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchMatches = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await axios.get(
        "http://127.0.0.1:8000/api/matches/"
      );

      setMatches(response.data);

    } catch (err) {
      console.error(err);
      setError("Unable to fetch matches. Please check backend server.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMatches();
  }, []);

  const liveMatches = matches.filter(
    (match) => match.status === "live"
  );

  return (
    <div className="dashboard">

      <div className="dashboard-header">

        <div>
          <p className="dashboard-subtitle">
            LIVE CRICKET CENTER
          </p>

          <h1>Live Matches 🏏</h1>

          <p className="dashboard-description">
            Follow live cricket scores and match updates.
          </p>
        </div>

        <button
          className="refresh-button"
          onClick={fetchMatches}
          disabled={loading}
        >
          <RefreshCw size={17} />
          Refresh
        </button>

      </div>

      {loading ? (

        <div className="empty-state">
          Loading live matches...
        </div>

      ) : error ? (

        <div className="empty-state error-state">
          {error}
        </div>

      ) : liveMatches.length === 0 ? (

        <div className="empty-state">
          <Radio size={40} />

          <h3>No Live Matches</h3>

          <p>Live matches will appear here.</p>
        </div>

      ) : (

        <div className="matches-grid">

          {liveMatches.map((match) => (

            <div className="match-card" key={match.id}>

              <div className="match-card-header">
                <span className="match-live-badge">
                  ● LIVE
                </span>

                <span>Match #{match.id}</span>
              </div>

              <div className="teams-container">

                <div className="team">
                  <div className="team-logo">
                    {match.team_a?.charAt(0)}
                  </div>

                  <h3>{match.team_a}</h3>
                </div>

                <span className="versus">VS</span>

                <div className="team">
                  <div className="team-logo">
                    {match.team_b?.charAt(0)}
                  </div>

                  <h3>{match.team_b}</h3>
                </div>

              </div>

              <div className="match-score">

                <div>
                  <span>Current Score</span>

                  <h2>
                    {match.runs || 0}/{match.wickets || 0}
                  </h2>
                </div>

                <div className="overs">
                  <span>Overs</span>

                  <h3>
                    {match.current_over || 0}.
                    {match.current_ball || 0}
                  </h3>
                </div>

              </div>

            </div>

          ))}

        </div>

      )}

    </div>
  );
}

export default LiveMatches;
import React, { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";
import {
  ArrowLeft,
  Trophy,
  Radio,
  Activity
} from "lucide-react";

import "../styles/Matches.css";

function MatchDetails() {

  const { id } = useParams();
  const navigate = useNavigate();

  const [match, setMatch] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {

    const fetchMatch = async () => {

      try {

        const response = await axios.get(
          `http://127.0.0.1:8000/api/matches/${id}`
        );

        setMatch(response.data);

      } catch (err) {

        console.error(err);
        setError("Unable to load match details.");

      } finally {

        setLoading(false);

      }

    };

    fetchMatch();

  }, [id]);

  if (loading) {
    return (
      <div className="dashboard">
        <h2>Loading Match Details...</h2>
      </div>
    );
  }

  if (error || !match) {
    return (
      <div className="dashboard">
        <h2>{error || "Match not found"}</h2>

        <button
          className="refresh-button"
          onClick={() => navigate("/live-matches")}
        >
          <ArrowLeft size={18} />
          Back to Matches
        </button>
      </div>
    );
  }

  return (

    <div className="dashboard">

      <button
        className="refresh-button"
        onClick={() => navigate("/live-matches")}
      >
        <ArrowLeft size={18} />
        Back to Matches
      </button>

      <div className="dashboard-header" style={{ marginTop: 30 }}>

        <div>
          <p className="dashboard-subtitle">
            MATCH DETAILS
          </p>

          <h1>
            {match.team_a} vs {match.team_b}
          </h1>

          <p className="dashboard-description">
            Match ID: {match.id}
          </p>
        </div>

        <span className="match-live-badge">
          {match.status?.toUpperCase()}
        </span>

      </div>

      <section className="dashboard-section">

        <div className="teams-container">

          <div className="team">

            <div className="team-logo">
              {match.team_a?.charAt(0)}
            </div>

            <h3>{match.team_a}</h3>

          </div>

          <Trophy size={30} color="#00d084" />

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

      </section>

      <section className="dashboard-section">

        <h2>
          <Activity size={22} color="#00d084" />
          Match Information
        </h2>

        <p style={{ marginTop: 20 }}>
          Status: {match.status}
        </p>

        <p style={{ marginTop: 15 }}>
          Team A: {match.team_a}
        </p>

        <p style={{ marginTop: 15 }}>
          Team B: {match.team_b}
        </p>

        <p style={{ marginTop: 15 }}>
          Match ID: {match.id}
        </p>

      </section>

    </div>

  );

}

export default MatchDetails;
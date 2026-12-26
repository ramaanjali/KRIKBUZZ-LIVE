import React, { useEffect, useState } from "react";
import axios from "axios";
import {
  Trophy,
  Medal,
  Search,
  RefreshCw,
  TrendingUp,
  Users
} from "lucide-react";
import "../styles/Matches.css";

function Rankings() {
  const [players, setPlayers] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchRankings = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await axios.get(
        "http://127.0.0.1:8000/api/players/"
      );

      setPlayers(
        Array.isArray(response.data) ? response.data : []
      );
    } catch (err) {
      console.error("Rankings API Error:", err);
      setError("Unable to load rankings. Please check your backend API.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRankings();
  }, []);

  const filteredPlayers = players
    .filter((player) =>
      (player.name || player.player_name || "")
        .toLowerCase()
        .includes(search.toLowerCase())
    )
    .sort(
      (a, b) =>
        (b.runs || b.total_runs || 0) -
        (a.runs || a.total_runs || 0)
    );

  return (
    <div className="page-container">

      <div className="page-header">
        <div>
          <h1>
            <Trophy size={28} />
            Player Rankings
          </h1>
          <p>Top cricket players ranked by their performance.</p>
        </div>

        <button className="refresh-btn" onClick={fetchRankings}>
          <RefreshCw size={17} />
          Refresh
        </button>
      </div>

      <div className="stats-grid">

        <div className="stat-card">
          <Users />
          <h3>Total Players</h3>
          <h2>{players.length}</h2>
        </div>

        <div className="stat-card">
          <Trophy />
          <h3>Ranked Players</h3>
          <h2>{filteredPlayers.length}</h2>
        </div>

        <div className="stat-card">
          <TrendingUp />
          <h3>Top Performer</h3>
          <h2>
            {filteredPlayers.length > 0
              ? filteredPlayers[0].name ||
                filteredPlayers[0].player_name ||
                "Player"
              : "—"}
          </h2>
        </div>

      </div>

      <div className="search-container">
        <Search size={20} />

        <input
          type="text"
          placeholder="Search players..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {loading && <p>Loading rankings...</p>}

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      {!loading && !error && (
        <div className="rankings-list">

          {filteredPlayers.map((player, index) => (
            <div
              className="match-card"
              key={player.id || index}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: "20px",
                marginBottom: "15px",
                padding: "20px"
              }}
            >

              <div style={{
                display: "flex",
                alignItems: "center",
                gap: "18px"
              }}>
                <div>
                  {index === 0 ? (
                    <Trophy size={28} />
                  ) : index === 1 ? (
                    <Medal size={28} />
                  ) : index === 2 ? (
                    <Medal size={24} />
                  ) : (
                    <strong>#{index + 1}</strong>
                  )}
                </div>

                <div>
                  <h3>
                    {player.name ||
                      player.player_name ||
                      "Unknown Player"}
                  </h3>

                  <p>
                    {player.role ||
                      player.playing_role ||
                      "Cricket Player"}
                  </p>
                </div>
              </div>

              <div style={{ textAlign: "right" }}>
                <h3>
                  {player.runs ?? player.total_runs ?? 0}
                </h3>
                <p>Total Runs</p>
              </div>

            </div>
          ))}

          {filteredPlayers.length === 0 && (
            <div className="empty-state">
              <Trophy size={40} />
              <h3>No Rankings Available</h3>
              <p>Player records will appear here when available.</p>
            </div>
          )}

        </div>
      )}

    </div>
  );
}

export default Rankings;
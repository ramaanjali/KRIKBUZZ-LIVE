import React, { useEffect, useState } from "react";
import axios from "axios";
import {
  Users,
  Trophy,
  Target,
  Activity,
  Search,
  RefreshCw,
  AlertCircle
} from "lucide-react";
import "../styles/Matches.css";

function PlayerStats() {
  const [players, setPlayers] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchPlayers = async () => {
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
      console.error("Player stats error:", err);
      setError("Unable to load player statistics. Please check the backend API.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchPlayers();
  }, []);

  const filteredPlayers = players.filter((player) =>
    (player.name || player.player_name || "")
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1>
            <Users size={28} /> Player Statistics
          </h1>
          <p>Explore cricket player performance and statistics.</p>
        </div>

        <button className="refresh-btn" onClick={fetchPlayers}>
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
          <h3>Player Records</h3>
          <h2>{players.length}</h2>
        </div>

        <div className="stat-card">
          <Activity />
          <h3>Statistics</h3>
          <h2>{players.length > 0 ? "Available" : "—"}</h2>
        </div>
      </div>

      <div className="search-container">
        <Search size={20} />
        <input
          type="text"
          placeholder="Search player..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {loading && <p>Loading player statistics...</p>}

      {error && (
        <div className="error-message">
          <AlertCircle size={18} />
          {error}
        </div>
      )}

      {!loading && !error && filteredPlayers.length === 0 && (
        <div className="empty-state">
          <Users size={40} />
          <h3>No Players Found</h3>
          <p>Player information will appear here when available.</p>
        </div>
      )}

      <div className="players-grid">
        {filteredPlayers.map((player, index) => (
          <div
            className="player-card"
            key={player.id || index}
          >
            <div className="player-avatar">
              <Users size={28} />
            </div>

            <h3>{player.name || player.player_name || "Unknown Player"}</h3>

            <p>
              {player.role || player.playing_role || "Cricket Player"}
            </p>

            <div className="player-details">
              <span>
                <Target size={15} />
                Runs: {player.runs ?? player.total_runs ?? 0}
              </span>

              <span>
                <Trophy size={15} />
                Wickets: {player.wickets ?? player.total_wickets ?? 0}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default PlayerStats;
import React from "react";
import "../styles/Navbar.css";
import {
  Menu,
  Search,
  Bell,
  UserCircle,
  Trophy
} from "lucide-react";

function Navbar({ onMenuClick }) {
  return (
    <nav className="navbar">

      <div className="navbar-left">

        <button className="menu-btn" onClick={onMenuClick}>
          <Menu size={24} />
        </button>

        <div className="logo">
          <Trophy size={28} />

          <h2>
            KRIK<span>BUZZ</span>
          </h2>
        </div>

      </div>

      <div className="navbar-search">

        <Search size={20} />

        <input
          type="text"
          placeholder="Search teams, players, matches..."
        />

      </div>

      <div className="navbar-right">

        <button className="notification-btn">
          <Bell size={22} />
          <span className="notification-dot"></span>
        </button>

        <div className="profile">
          <UserCircle size={28} />
          <span>Admin</span>
        </div>

      </div>

    </nav>
  );
}

export default Navbar;


// ==========================================
// KRIKBUZZ LIVE - SIDEBAR NAVIGATION
// ==========================================

import React from "react";

import {
  LayoutDashboard,
  Radio,
  Brain,
  Trophy,
  History,
  Users,
  ShieldCheck,
  MessageCircle,
  Settings,
  HelpCircle,
  LogOut,
  X
} from "lucide-react";

import { NavLink } from "react-router-dom";

import "../styles/Sidebar.css";


// ==========================================
// SIDEBAR MENU ITEMS
// ==========================================

const menuItems = [

  {
    title: "MAIN MENU",
    items: [
      {
        name: "Dashboard",
        path: "/dashboard",
        icon: LayoutDashboard
      },
      {
        name: "Live Matches",
        path: "/live-matches",
        icon: Radio,
        badge: "LIVE"
      },
      {
        name: "AI Predictions",
        path: "/predictions",
        icon: Brain
      }
    ]
  },

  {
    title: "CRICKET",
    items: [
      {
        name: "Team Rankings",
        path: "/rankings",
        icon: Trophy
      },
      {
        name: "Match History",
        path: "/history",
        icon: History
      },
      {
        name: "Player Statistics",
        path: "/player-stats",
        icon: Users
      }
    ]
  },

  {
    title: "MORE",
    items: [
      {
        name: "AI Cricket Assistant",
        path: "/chatbot",
        icon: MessageCircle
      },
      {
        name: "Admin Dashboard",
        path: "/admin",
        icon: ShieldCheck
      }
    ]
  }

];


// ==========================================
// SIDEBAR COMPONENT
// ==========================================

function Sidebar({ isOpen = true, onClose }) {

  return (

    <>

      {isOpen && (
        <div
          className="sidebar-overlay"
          onClick={onClose}
        />
      )}

      <aside
        className={`sidebar ${isOpen ? "sidebar-open" : ""}`}
      >

        {/* SIDEBAR HEADER */}

        <div className="sidebar-header">

          <div className="sidebar-brand">

            <div className="brand-icon">
              <Trophy size={23} />
            </div>

            <div>
              <h2>KRIK<span>BUZZ</span></h2>
              <p>LIVE CRICKET CENTRE</p>
            </div>

          </div>

          <button
            className="sidebar-close"
            onClick={onClose}
            aria-label="Close sidebar"
          >
            <X size={22} />
          </button>

        </div>


        {/* LIVE STATUS */}

        <div className="sidebar-live-status">

          <span className="live-indicator"></span>

          <span>LIVE CRICKET UPDATES</span>

        </div>


        {/* NAVIGATION MENU */}

        <nav className="sidebar-navigation">

          {menuItems.map((section, index) => (

            <div
              className="sidebar-section"
              key={index}
            >

              <h4 className="sidebar-section-title">
                {section.title}
              </h4>

              {section.items.map((item) => {

                const Icon = item.icon;

                return (

                  <NavLink
                    key={item.path}
                    to={item.path}
                    onClick={onClose}
                    className={({ isActive }) =>
                      `sidebar-link ${isActive ? "active" : ""}`
                    }
                  >

                    <Icon size={20} />

                    <span>{item.name}</span>

                    {item.badge && (

                      <span className="sidebar-badge">
                        {item.badge}
                      </span>

                    )}

                  </NavLink>

                );

              })}

            </div>

          ))}

        </nav>


        {/* BOTTOM SECTION */}

        <div className="sidebar-bottom">

          <NavLink
            to="/settings"
            className={({ isActive }) =>
              `sidebar-link ${isActive ? "active" : ""}`
            }
          >
            <Settings size={20} />
            <span>Settings</span>
          </NavLink>

          <NavLink
            to="/help"
            className={({ isActive }) =>
              `sidebar-link ${isActive ? "active" : ""}`
            }
          >
            <HelpCircle size={20} />
            <span>Help & Support</span>
          </NavLink>


          {/* USER PROFILE */}

          <div className="sidebar-user">

            <div className="user-avatar">
              A
            </div>

            <div className="user-details">
              <h4>Admin User</h4>
              <p>Administrator</p>
            </div>

            <button
              className="logout-btn"
              title="Logout"
              onClick={() => {
                window.location.href = "/login";
              }}
            >
              <LogOut size={19} />
            </button>

          </div>

        </div>

      </aside>

    </>

  );

}

export default Sidebar;

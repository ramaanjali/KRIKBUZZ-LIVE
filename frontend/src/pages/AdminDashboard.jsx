import React from "react";
import {
  ShieldCheck,
  Users,
  Trophy,
  Radio,
  Activity
} from "lucide-react";

function AdminDashboard() {

  return (
    <div style={{
      minHeight: "100vh",
      padding: "30px",
      background: "#0b1511",
      color: "#ffffff"
    }}>

      <h1 style={{ color: "#00d084", marginBottom: "10px" }}>
        <ShieldCheck size={28} /> Admin Dashboard
      </h1>

      <p style={{ color: "#8fa398", marginBottom: "30px" }}>
        Welcome to KRIKBUZZ LIVE Administration Panel.
      </p>

      <div style={{
        display: "grid",
        gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
        gap: "20px"
      }}>

        {[
          { title: "Total Users", icon: Users },
          { title: "Total Matches", icon: Trophy },
          { title: "Live Matches", icon: Radio },
          { title: "System Status", icon: Activity }
        ].map((item, index) => {

          const Icon = item.icon;

          return (
            <div key={index} style={{
              background: "#172a20",
              padding: "25px",
              borderRadius: "12px",
              border: "1px solid #304638"
            }}>

              <Icon size={28} color="#00d084" />

              <h3 style={{ marginTop: "15px" }}>
                {item.title}
              </h3>

              <p style={{
                color: "#00d084",
                marginTop: "10px"
              }}>
                Manage {item.title}
              </p>

            </div>
          );
        })}

      </div>

    </div>
  );
}

export default AdminDashboard;
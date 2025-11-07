import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import "./Dashboard.css";

function Dashboard({ onLogout }) {
  const [states, setStates] = useState([]);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    fetchStates();
  }, []);

  const fetchStates = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/states");
      const data = await response.json();
      setStates(data || []);
    } catch (error) {
      setMessage("Error fetching states");
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    if (onLogout) onLogout();
    navigate("/");
  };

  return (
    <div className="dashboard-wrapper">
      <div className="dashboard-header">
        <h1 className="dashboard-title">Nigerian States Dashboard</h1>
        <button className="logout-btn" onClick={handleLogout}>
          Logout
        </button>
      </div>

      {message && <p className="status-message">{message}</p>}

      <div className="dashboard-content">
        {states.length > 0 ? (
          <div className="state-grid">
            {states.map((state) => (
              <div key={state.id} className="state-card">
                <h2>{state.name}</h2>
                <p>
                  <strong>Capital:</strong> {state.capital}
                </p>
                <p>
                  <strong>Region:</strong> {state.region}
                </p>
                <p>
                  <strong>Slogan:</strong> {state.slogan}
                </p>
                <p>
                  <strong>Population:</strong> {state.population?.toLocaleString()}
                </p>
                <p>
                  <strong>Landmarks:</strong> {state.landmarks}
                </p>
              </div>
            ))}
          </div>
        ) : (
          <p className="no-states">No states data available.</p>
        )}
      </div>
    </div>
  );
}

export default Dashboard;

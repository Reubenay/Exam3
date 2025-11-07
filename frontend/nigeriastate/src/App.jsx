import { useState } from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import SignUp from "./signup";
import Login from "./login";
import Dashboard from "./Dashboard";


export default function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  const handleLogin = () => {
    setIsAuthenticated(true);
  };

  const handleLogout = () => {
    setIsAuthenticated(false);
  };

  return (
    <div>
      <Routes>
        {}
        <Route
          path="/"
          element={
            isAuthenticated ? (
              <Navigate to="/homepage" replace />
            ) : (
              <Login onLoginSuccess={handleLogin} />
            )
          }
        />

        {}
        <Route path="/signup" element={<SignUp />} />

        {}
        <Route
          path="/homepage"
          element={
            isAuthenticated ? (
              <Dashboard onLogout={handleLogout} />
            ) : (
              <Navigate to="/" replace />
            )
          }
        />

        {}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </div>
  );
}

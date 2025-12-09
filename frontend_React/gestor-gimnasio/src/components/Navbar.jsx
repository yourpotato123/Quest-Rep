import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import "../styles/Navbar.css";

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav className="navbar">
      <h1 className="navbar-logo">Quest & Rep – Cada repetición es parte de tu misión</h1>

      <ul className="navbar-links">
        {user ? (
          <>
            <li><Link to="/">Inicio</Link></li>
            <li><Link to="/rutinas">Rutinas</Link></li>
            <li><Link to="/ejercicios">Ejercicios</Link></li>
            <li>
              <span style={{ marginRight: "1rem", color: "#e0e0e0" }}>Hola, {user.username}</span>
              <button
                onClick={handleLogout}
                style={{
                  background: "transparent",
                  border: "1px solid #fff",
                  color: "white",
                  padding: "4px 12px",
                  borderRadius: "4px",
                  cursor: "pointer"
                }}
              >
                Salir
              </button>
            </li>
          </>
        ) : (
          <li><Link to="/login">Ingresar</Link></li>
        )}
      </ul>
    </nav>
  );
}

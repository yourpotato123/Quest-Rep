import { Link } from "react-router-dom";
import "../styles/Navbar.css";

export default function Navbar() {
  return (
    <nav className="navbar">
      <h1 className="navbar-logo">Quest & Rep – Cada repetición es parte de tu misión</h1>

      <ul className="navbar-links">
        <li><Link to="/">Inicio</Link></li>
        <li><Link to="/rutinas">Rutinas</Link></li>
        <li><Link to="/ejercicios">Ejercicios</Link></li>
      </ul>
    </nav>
  );
}

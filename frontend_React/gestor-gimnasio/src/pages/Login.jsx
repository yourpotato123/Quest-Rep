import { useState } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Login() {
    const [isRegistering, setIsRegistering] = useState(false);
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [email, setEmail] = useState("");
    const [error, setError] = useState("");
    const { login, register } = useAuth();
    const navigate = useNavigate();
    const location = useLocation();

    const from = location.state?.from?.pathname || "/rutinas";

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");
        try {
            if (isRegistering) {
                await register(username, password, email);
            } else {
                await login(username, password);
            }
            navigate(from, { replace: true });
        } catch (err) {
            if (isRegistering) {
                setError(err.response?.data?.detail || "Error al registrar usuario");
            } else {
                setError("Usuario o contraseña incorrectos");
            }
        }
    };

    return (
        <div style={{
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            height: "80vh",
            background: "#f0f2f5"
        }}>
            <div className="form-container">
                <h2 style={{ textAlign: "center", marginBottom: "1.5rem", color: "#333" }}>
                    {isRegistering ? "Crear Cuenta" : "Iniciar Sesión"}
                </h2>

                {error && (
                    <div style={{
                        background: "#ffebee",
                        color: "#c62828",
                        padding: "10px",
                        borderRadius: "6px",
                        marginBottom: "1rem",
                        textAlign: "center"
                    }}>
                        {error}
                    </div>
                )}

                <form onSubmit={handleSubmit}>
                    <div style={{ marginBottom: "1rem" }}>
                        <label style={{ display: "block", marginBottom: "0.5rem", color: "#666" }}>Usuario</label>
                        <input
                            type="text"
                            value={username}
                            onChange={(e) => setUsername(e.target.value)}
                            style={{
                                width: "100%",
                                padding: "10px",
                                borderRadius: "6px",
                                border: "1px solid #ddd",
                                fontSize: "16px"
                            }}
                            required
                        />
                    </div>

                    {isRegistering && (
                        <div style={{ marginBottom: "1rem" }}>
                            <label style={{ display: "block", marginBottom: "0.5rem", color: "#666" }}>Email (Opcional)</label>
                            <input
                                type="email"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                style={{
                                    width: "100%",
                                    padding: "10px",
                                    borderRadius: "6px",
                                    border: "1px solid #ddd",
                                    fontSize: "16px"
                                }}
                            />
                        </div>
                    )}

                    <div style={{ marginBottom: "1.5rem" }}>
                        <label style={{ display: "block", marginBottom: "0.5rem", color: "#666" }}>Contraseña</label>
                        <input
                            type="password"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                            style={{
                                width: "100%",
                                padding: "10px",
                                borderRadius: "6px",
                                border: "1px solid #ddd",
                                fontSize: "16px"
                            }}
                            required
                        />
                    </div>

                    <button
                        type="submit"
                        style={{
                            width: "100%",
                            padding: "12px",
                            background: "#4CAF50",
                            color: "white",
                            border: "none",
                            borderRadius: "6px",
                            fontSize: "16px",
                            fontWeight: "bold",
                            cursor: "pointer",
                            transition: "background 0.2s"
                        }}
                    >
                        {isRegistering ? "Registrarse" : "Ingresar"}
                    </button>
                </form>

                <div style={{ marginTop: "1rem", textAlign: "center" }}>
                    <button
                        type="button"
                        onClick={() => {
                            setIsRegistering(!isRegistering);
                            setError("");
                        }}
                        style={{
                            background: "none",
                            border: "none",
                            color: "#2196F3",
                            cursor: "pointer",
                            textDecoration: "underline"
                        }}
                    >
                        {isRegistering
                            ? "¿Ya tienes cuenta? Inicia sesión"
                            : "¿No tienes cuenta? Regístrate"}
                    </button>
                </div>
            </div>
        </div>
    );
}

import { createContext, useState, useEffect, useContext } from "react";
import { api } from "../api/axiosClient";
import axios from "axios";

const AuthContext = createContext();

export const useAuth = () => {
    const context = useContext(AuthContext);
    if (!context) throw new Error("useAuth must be used within an AuthProvider");
    return context;
};

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    // Al iniciar, verificar si hay token
    useEffect(() => {
        const checkAuth = async () => {
            const token = localStorage.getItem("token");
            if (token) {
                try {
                    // Opcional: validar token con el backend
                    const response = await api.get("/usuarios/me");
                    setUser(response.data);
                } catch (error) {
                    console.error("Token inválido o expirado", error);
                    localStorage.removeItem("token");
                    setUser(null);
                }
            }
            setLoading(false);
        };

        checkAuth();
    }, []);

    const login = async (username, password) => {
        try {
            // FASTAPI espera Form Data para OAuth2
            const formData = new FormData();
            formData.append("username", username);
            formData.append("password", password);

            const response = await axios.post("http://localhost:8000/api/auth/token", formData);

            const { access_token } = response.data;
            localStorage.setItem("token", access_token);

            // Obtener datos del usuario
            const userResponse = await api.get("/usuarios/me", {
                headers: { Authorization: `Bearer ${access_token}` }
            });

            setUser(userResponse.data);
            return true;
        } catch (error) {
            console.error("Error al iniciar sesión", error);
            throw error;
        }
    };

    const register = async (username, password, email) => {
        try {
            await api.post("/usuarios/", {
                username,
                password,
                email
            });
            // Opcional: Auto-login luego del registro
            await login(username, password);
            return true;
        } catch (error) {
            console.error("Error al registrar usuario", error);
            throw error;
        }
    };

    const logout = () => {
        localStorage.removeItem("token");
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{ user, login, register, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
};

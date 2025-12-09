import { Navigate, useLocation } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

export default function ProtectedRoute({ children }) {
    const { user, loading } = useAuth();
    const location = useLocation();

    if (loading) {
        return <div style={{ padding: "2rem", textAlign: "center" }}>Cargando sesión...</div>;
    }

    if (!user) {
        // Redirigir al login y guardar la ubicación intentada
        return <Navigate to="/login" state={{ from: location }} replace />;
    }

    return children;
}

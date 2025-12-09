import { BrowserRouter, Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Navbar from "./components/Navbar";

// RUTINAS
import RutinaList from "./pages/Rutinas/RutinasList";
import RutinaFormPage from "./pages/Rutinas/RutinaFormPage";
import RutinaEdit from "./pages/Rutinas/RutinaEdit";
import RutinaDetalle from "./pages/Rutinas/RutinaDetalle";

// EJERCICIOS
import EjerciciosList from "./pages/Ejercicios/EjerciciosList";
import EjercicioFormPage from "./pages/Ejercicios/EjercicioFormPage";

import { AuthProvider } from "./context/AuthContext";
import ProtectedRoute from "./components/Common/ProtectedRoute";
import Login from "./pages/Login";

export default function App() {
  console.log("App cargó!");
  return (
    <BrowserRouter>
      <AuthProvider>
        <Navbar />
        <main>
          <Routes>
            <Route path="/login" element={<Login />} />

            {/* Rutas Públicas (opcional) o Home protegido? */}
            <Route path="/" element={<Home />} />

            {/* Rutas Protegidas */}
            <Route path="/rutinas" element={
              <ProtectedRoute>
                <RutinaList />
              </ProtectedRoute>
            } />
            <Route path="/rutinas/nueva" element={
              <ProtectedRoute>
                <RutinaFormPage />
              </ProtectedRoute>
            } />
            <Route path="/rutinas/:id" element={
              <ProtectedRoute>
                <RutinaDetalle />
              </ProtectedRoute>
            } />
            <Route path="/rutinas/:id/editar" element={
              <ProtectedRoute>
                <RutinaEdit />
              </ProtectedRoute>
            } />

            {/* EJERCICIOS */}
            <Route path="/rutinas/:id/ejercicios" element={
              <ProtectedRoute>
                <EjerciciosList />
              </ProtectedRoute>
            } />
            <Route
              path="/rutinas/:id/ejercicios/nuevo"
              element={
                <ProtectedRoute>
                  <EjercicioFormPage />
                </ProtectedRoute>
              }
            />
            <Route path="/ejercicios" element={
              <ProtectedRoute>
                <EjerciciosList />
              </ProtectedRoute>
            } />
            <Route path="/ejercicios/crear" element={
              <ProtectedRoute>
                <EjercicioFormPage />
              </ProtectedRoute>
            } />
          </Routes>
        </main>
      </AuthProvider>
    </BrowserRouter>
  );
}

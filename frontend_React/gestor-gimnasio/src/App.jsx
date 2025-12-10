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

export default function App() {
  console.log("App cargó!");
  return (
    <BrowserRouter>
      <Navbar />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />

          {/* RUTINAS */}
          <Route path="/rutinas" element={<RutinaList />} />
          <Route path="/rutinas/nueva" element={<RutinaFormPage />} />
          <Route path="/rutinas/:id" element={<RutinaDetalle />} />
          <Route path="/rutinas/:id/editar" element={<RutinaEdit />} />

          {/* EJERCICIOS */}
          <Route path="/rutinas/:id/ejercicios" element={<EjerciciosList />} />
          <Route path="/rutinas/:id/ejercicios/nuevo" element={<EjercicioFormPage />} />
          <Route path="/ejercicios" element={<EjerciciosList />} />
          <Route path="/ejercicios/crear" element={<EjercicioFormPage />} />
        </Routes>
      </main>
    </BrowserRouter>
  );
}

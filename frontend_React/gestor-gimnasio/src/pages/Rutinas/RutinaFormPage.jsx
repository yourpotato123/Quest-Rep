import { useState } from "react";
import { useRutinas } from "../../hooks/useRutinas";
import { useNavigate } from "react-router-dom";
import RutinaForm from "../../components/Rutinas/RutinaForm";

export default function RutinaFormPage() {
  const { crearRutina } = useRutinas();
  const navigate = useNavigate();

  const [loading, setLoading] = useState(false);

  const handleCreate = async (data) => {
    setLoading(true);
    await crearRutina(data);
    setLoading(false);
    navigate("/rutinas");
  };

  return (
    <div className="form-container">
      <h2>Crear Rutina</h2>

      <RutinaForm onSubmit={handleCreate} loading={loading} />

      <button className="btn-secondary" onClick={() => navigate(-1)}>
        Volver
      </button>
    </div>
  );
}

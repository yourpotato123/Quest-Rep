import { useNavigate } from "react-router-dom";
import { useEjercicios } from "../../hooks/useEjercicios";
import EjercicioBaseForm from "../../components/Ejercicios/EjercicioForm";

export default function EjercicioFormPage() {
  const { crearEjercicio, loading } = useEjercicios();
  const navigate = useNavigate();

  const handleCreate = async (data) => {
    const nuevo = await crearEjercicio(data);
    if (nuevo) {
      navigate("/ejercicios", { state: { recargar: true } });
    }
  };

  return (
    <div className="form-container">
      <h2>Crear Ejercicio</h2>

      <EjercicioBaseForm onSubmit={handleCreate} loading={loading} />

      <button className="btn-secondary" onClick={() => navigate(-1)}>
        Volver
      </button>
    </div>
  );
}

import { useState } from "react";

export default function EjercicioBaseForm({ onSubmit, loading = false }) {
  const [nombre, setNombre] = useState("");
  const [notas, setNotas] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    onSubmit({
      nombre,
      notas,
      dia_semana: null,
      series: null,
      repeticiones: null,
      peso: null,
      rutina_id: null
    });
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        placeholder="Nombre del ejercicio"
        value={nombre}
        onChange={(e) => setNombre(e.target.value)}
        required
      />

      <input
        placeholder="Notas"
        value={notas}
        onChange={(e) => setNotas(e.target.value)}
      />

      <button type="submit" disabled={loading}>
        {loading ? "Guardando..." : "Guardar"}
      </button>
    </form>
  );
}

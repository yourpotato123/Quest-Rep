import { useState } from "react";

export default function EjercicioRutinaForm({ defaultValues, onSubmit, loading }) {
  const [dia_semana, setDia] = useState(defaultValues.dia_semana || "");
  const [series, setSeries] = useState(defaultValues.series || "");
  const [repeticiones, setRepeticiones] = useState(defaultValues.repeticiones || "");
  const [peso, setPeso] = useState(defaultValues.peso || "");
  const [notas, setNotas] = useState(defaultValues.notas || "");

  const dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"];

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({
      dia_semana,
      series: parseInt(series),
      repeticiones: parseInt(repeticiones),
      peso: peso ? parseFloat(peso) : null,
      notas
    });
  };

  return (
    <form onSubmit={handleSubmit}>
      <select value={dia_semana} onChange={(e) => setDia(e.target.value)}>
        <option value="">Seleccionar día</option>
        {dias.map((d) => (
          <option key={d} value={d}>{d}</option>
        ))}
      </select>

      <input
        type="number"
        placeholder="Series"
        value={series}
        onChange={(e) => setSeries(e.target.value)}
        required
      />

      <input
        type="number"
        placeholder="Repeticiones"
        value={repeticiones}
        onChange={(e) => setRepeticiones(e.target.value)}
        required
      />

      <input
        type="number"
        placeholder="Peso (kg)"
        value={peso}
        onChange={(e) => setPeso(e.target.value)}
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

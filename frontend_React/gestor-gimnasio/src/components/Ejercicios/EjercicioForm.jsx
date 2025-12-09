import { useState } from "react";

export default function EjercicioForm({
  defaultValues = {},
  onSubmit,
  loading = false
}) {
  const [nombre, setNombre] = useState(defaultValues.nombre || "");
  const [descripcion, setDescripcion] = useState(defaultValues.descripcion || "");
  const [series, setSeries] = useState(defaultValues.series || "");
  const [repeticiones, setRepeticiones] = useState(defaultValues.repeticiones || "");
  const [peso, setPeso] = useState(defaultValues.peso || "");
  const [notas, setNotas] = useState(defaultValues.notas || "");

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({
      nombre,
      descripcion: descripcion || null,
      series: series ? parseInt(series) : null,
      repeticiones: repeticiones ? parseInt(repeticiones) : null,
      peso: peso ? parseFloat(peso) : null,
      notas: notas || null,
    });
  };

  return (
    <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
      <div>
        <label style={{ display: "block", marginBottom: "0.5rem", fontWeight: "bold" }}>
          Nombre del ejercicio *
        </label>
        <input
          type="text"
          placeholder="Ej: Press de banca"
          value={nombre}
          onChange={(e) => setNombre(e.target.value)}
          required
          style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
        />
      </div>

      <div>
        <label style={{ display: "block", marginBottom: "0.5rem" }}>
          Descripción (opcional)
        </label>
        <textarea
          placeholder="Descripción del ejercicio"
          value={descripcion}
          onChange={(e) => setDescripcion(e.target.value)}
          rows={3}
          style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
        />
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: "1rem" }}>
        <div>
          <label style={{ display: "block", marginBottom: "0.5rem" }}>
            Series
          </label>
          <input
            type="number"
            placeholder="3"
            value={series}
            onChange={(e) => setSeries(e.target.value)}
            min="1"
            style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
          />
        </div>

        <div>
          <label style={{ display: "block", marginBottom: "0.5rem" }}>
            Repeticiones
          </label>
          <input
            type="number"
            placeholder="10"
            value={repeticiones}
            onChange={(e) => setRepeticiones(e.target.value)}
            min="1"
            style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
          />
        </div>

        <div>
          <label style={{ display: "block", marginBottom: "0.5rem" }}>
            Peso (kg)
          </label>
          <input
            type="number"
            placeholder="20"
            value={peso}
            onChange={(e) => setPeso(e.target.value)}
            min="0"
            step="0.5"
            style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
          />
        </div>
      </div>

      <div>
        <label style={{ display: "block", marginBottom: "0.5rem" }}>
          Notas
        </label>
        <input
          type="text"
          placeholder="Ej: Mantener la espalda recta"
          value={notas}
          onChange={(e) => setNotas(e.target.value)}
          style={{ width: "100%", padding: "8px", borderRadius: "4px", border: "1px solid #ddd" }}
        />
      </div>

      <button
        type="submit"
        disabled={loading}
        style={{
          padding: "10px 20px",
          background: loading ? "#ccc" : "#4CAF50",
          color: "white",
          border: "none",
          borderRadius: "4px",
          cursor: loading ? "not-allowed" : "pointer",
          fontWeight: "bold"
        }}
      >
        {loading ? "Guardando..." : "Guardar"}
      </button>
    </form>
  );
}

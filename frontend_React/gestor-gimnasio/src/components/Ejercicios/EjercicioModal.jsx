import { useState } from "react";
import EjercicioForm from "./EjercicioForm";

export default function EjercicioModal({ ejercicio, onClose, onSave }) {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (data) => {
    try {
      setLoading(true);
      setError("");
      await onSave(data); // Llama al hook editarEjercicio en RutinaEdit
      onClose(); // Cerrar modal automáticamente después de guardar exitosamente
    } catch (err) {
      setError("Error al guardar el ejercicio");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        position: "fixed",
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        background: "rgba(0,0,0,0.5)",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        zIndex: 1000
      }}
      onClick={onClose} // Cierra al hacer click fuera del modal
    >
      <div
        onClick={(e) => e.stopPropagation()} // Evita que el click dentro cierre el modal
        style={{
          background: "white",
          padding: "2rem",
          borderRadius: "8px",
          minWidth: "300px",
          maxWidth: "500px",
          width: "100%"
        }}
      >
        <h3>Editar Ejercicio</h3>

        {error && <p style={{ color: "red" }}>{error}</p>}

        <EjercicioForm
          defaultValues={ejercicio}
          loading={loading}
          onSubmit={handleSubmit}
        />

        <div style={{ display: "flex", justifyContent: "flex-end", marginTop: "1rem" }}>
          <button
            onClick={onClose}
            style={{ marginRight: "1rem" }}
            disabled={loading}
          >
            Cerrar
          </button>
        </div>
      </div>
    </div>
  );
}

import { useState } from "react";

export default function DiaSemana({ dia, ejercicios, onDrop, onDragOver, onEjercicioClick, onDeleteEjercicio }) {
  const [isDraggingOver, setIsDraggingOver] = useState(false);

  const handleDragEnter = (e) => {
    e.preventDefault();
    setIsDraggingOver(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDraggingOver(false);
  };

  const handleDrop = (e) => {
    setIsDraggingOver(false);
    onDrop(e, dia);
  };

  return (
    <div
      onDrop={handleDrop}
      onDragOver={onDragOver}
      onDragEnter={handleDragEnter}
      onDragLeave={handleDragLeave}
      style={{
        minHeight: "200px",
        padding: "10px",
        background: isDraggingOver ? "#e0f7fa" : "#f2f2f2",
        borderRadius: "8px",
        border: isDraggingOver ? "2px dashed #26a69a" : "2px solid transparent",
        transition: "background 0.2s, border 0.2s",
      }}
    >
      <strong>{dia}</strong>
      {ejercicios.map((ej) => (
        <div
          key={ej.id}
          style={{
            background: "white",
            padding: "6px 8px",
            marginTop: "6px",
            borderRadius: "6px",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            gap: "8px",
          }}
        >
          <span
            onClick={() => onEjercicioClick(ej)}
            style={{
              cursor: "pointer",
              flex: 1,
            }}
          >
            {ej.nombre}
          </span>
          <button
            onClick={(e) => {
              e.stopPropagation();
              onDeleteEjercicio(ej.id, dia);
            }}
            style={{
              background: "#f44336",
              color: "white",
              border: "none",
              borderRadius: "4px",
              padding: "4px 8px",
              cursor: "pointer",
              fontSize: "12px",
              fontWeight: "bold",
            }}
            title="Eliminar ejercicio"
          >
            ✕
          </button>
        </div>
      ))}
    </div>
  );
}

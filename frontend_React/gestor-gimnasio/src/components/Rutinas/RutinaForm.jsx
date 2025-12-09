import { useState } from "react";

export default function RutinaForm({ onSubmit, defaultValues = {} }) {
  const [nombre, setNombre] = useState(defaultValues.nombre || "");
  const [descripcion, setDescripcion] = useState(defaultValues.descripcion || "");

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({ nombre, descripcion });
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        placeholder="Nombre de la rutina"
        value={nombre}
        onChange={(e) => setNombre(e.target.value)}
      />

      <input
        placeholder="Descripción"
        value={descripcion}
        onChange={(e) => setDescripcion(e.target.value)}
      />

      <button type="submit">Guardar</button>
    </form>
  );
}

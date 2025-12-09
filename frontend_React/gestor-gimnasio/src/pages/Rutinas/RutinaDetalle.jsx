import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useRutinas } from "../../hooks/useRutinas";
import { useEjercicios } from "../../hooks/useEjercicios";
import { generateRoutinePDF } from "../../utils/RoutinePDFGenerator";
import ConfirmModal from "../../components/Common/ConfirmModal";

export default function RutinaDetalle() {
  const { id } = useParams();
  const navigate = useNavigate();

  const { rutinas, cargarRutinas, borrarRutina } = useRutinas();
  const { ejercicios, cargarEjercicios } = useEjercicios();

  const rutina = rutinas.find((r) => r.id == id);
  const [showDeleteModal, setShowDeleteModal] = useState(false);

  const [calendar, setCalendar] = useState({
    Lunes: [],
    Martes: [],
    Miércoles: [],
    Jueves: [],
    Viernes: [],
  });

  // Cargar rutinas al montar
  useEffect(() => {
    cargarRutinas();
  }, []);

  // Cargar todos los ejercicios
  useEffect(() => {
    cargarEjercicios();
  }, [cargarEjercicios]);

  // Reconstruir calendario cuando cambian los ejercicios
  useEffect(() => {
    if (ejercicios.length === 0) return;

    const base = {
      Lunes: [],
      Martes: [],
      Miércoles: [],
      Jueves: [],
      Viernes: [],
    };

    ejercicios
      .filter((e) => e.rutina_id == id)
      .forEach((ej) => {
        if (base[ej.dia_semana]) {
          base[ej.dia_semana].push(ej);
        }
      });

    setCalendar(base);
  }, [ejercicios, id]);

  const handleConfirmDelete = async () => {
    await borrarRutina(id);
    navigate("/rutinas");
  };

  if (!rutina) return <p>Cargando rutina...</p>;

  return (
    <div style={{ padding: "1rem" }}>
      <ConfirmModal
        isOpen={showDeleteModal}
        title="Eliminar Rutina"
        message="¿Estás seguro de que quieres eliminar esta rutina? Esta acción no se puede deshacer."
        onConfirm={handleConfirmDelete}
        onCancel={() => setShowDeleteModal(false)}
      />

      <h1 style={{ color: "white" }}>{rutina.nombre}</h1>
      <p style={{ color: "white" }}><strong>Descripción:</strong> {rutina.descripcion || "Sin descripción"}</p>

      <hr />

      {/* Calendario semanal - Solo lectura */}
      <h3 style={{ color: "white" }}>Calendario semanal</h3>
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(5, 1fr)",
          gap: "1rem",
          marginTop: "1rem",
        }}
      >
        {Object.keys(calendar).map((dia) => (
          <div
            key={dia}
            style={{
              minHeight: "200px",
              padding: "10px",
              background: "#f9f9f9",
              borderRadius: "8px",
              border: "2px solid #e0e0e0",
            }}
          >
            <strong>{dia}</strong>
            {calendar[dia].length === 0 ? (
              <p style={{ color: "#999", fontSize: "14px", marginTop: "10px" }}>
                Sin ejercicios
              </p>
            ) : (
              calendar[dia].map((ej) => (
                <div
                  key={ej.id}
                  style={{
                    background: "white",
                    padding: "8px",
                    marginTop: "8px",
                    borderRadius: "6px",
                    border: "1px solid #ddd",
                  }}
                >
                  <div style={{ fontWeight: "bold", marginBottom: "4px" }}>
                    {ej.nombre}
                  </div>
                  {(ej.series || ej.repeticiones || ej.peso) && (
                    <div style={{ fontSize: "13px", color: "#666" }}>
                      {ej.series && ej.repeticiones && (
                        <span>{ej.series} x {ej.repeticiones}</span>
                      )}
                      {ej.peso && (
                        <span style={{ marginLeft: "8px" }}>@ {ej.peso}kg</span>
                      )}
                    </div>
                  )}
                  {ej.nota && (
                    <div style={{ fontSize: "12px", color: "#888", marginTop: "4px", fontStyle: "italic" }}>
                      {ej.nota}
                    </div>
                  )}
                </div>
              ))
            )}
          </div>
        ))}
      </div>

      <hr style={{ marginTop: "2rem" }} />

      {/* Botones de acción */}
      <div style={{ display: "flex", gap: "1rem", marginTop: "1rem" }}>

        {/* Botón de Exportar PDF (Visible para todos) */}
        <button
          onClick={() => generateRoutinePDF(rutina, ejercicios)}
          style={{
            padding: "10px 20px",
            background: "#9C27B0", // Morado
            color: "white",
            border: "none",
            borderRadius: "6px",
            cursor: "pointer",
            fontWeight: "bold",
            display: "flex",
            alignItems: "center",
            gap: "8px"
          }}
        >
          <span>📄</span> Descargar PDF
        </button>

        {!rutina.es_plantilla && (
          <>
            <button
              onClick={() => navigate(`/rutinas/${id}/editar`)}
              style={{
                padding: "10px 20px",
                background: "#4CAF50",
                color: "white",
                border: "none",
                borderRadius: "6px",
                cursor: "pointer",
                fontWeight: "bold",
              }}
            >
              Editar Rutina
            </button>
            <button
              onClick={() => setShowDeleteModal(true)}
              style={{
                padding: "10px 20px",
                background: "#f44336",
                color: "white",
                border: "none",
                borderRadius: "6px",
                cursor: "pointer",
                fontWeight: "bold",
              }}
            >
              Eliminar Rutina
            </button>
          </>
        )}
        <button
          onClick={() => navigate("/rutinas")}
          style={{
            padding: "10px 20px",
            background: "#757575",
            color: "white",
            border: "none",
            borderRadius: "6px",
            cursor: "pointer",
          }}
        >
          Volver
        </button>
      </div>
    </div>
  );
}

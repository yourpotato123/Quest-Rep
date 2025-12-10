
import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { useRutinas } from "../../hooks/useRutinas";
import ConfirmModal from "../../components/Common/ConfirmModal";

export default function RutinasList() {
  const navigate = useNavigate();
  const {
    rutinas,
    loading,
    error,
    cargarRutinas,
    borrarRutina,
  } = useRutinas();

  const [confirmModal, setConfirmModal] = useState({ isOpen: false, id: null });

  useEffect(() => {
    cargarRutinas();
  }, [cargarRutinas]);

  const handleDeleteClick = (e, id) => {
    e.stopPropagation();
    setConfirmModal({ isOpen: true, id });
  };

  const handleConfirmDelete = async () => {
    if (confirmModal.id) {
      await borrarRutina(confirmModal.id);
      setConfirmModal({ isOpen: false, id: null });
    }
  };

  const handleEdit = (e, id) => {
    e.stopPropagation(); // Evitar que se active el click del card
    navigate(`/rutinas/${id}/editar`);
  };

  return (
    <div style={{ padding: "2rem", maxWidth: "1200px", margin: "0 auto" }}>
      <ConfirmModal
        isOpen={confirmModal.isOpen}
        title="Eliminar Rutina"
        message="¿Estás seguro de que quieres eliminar esta rutina? Esta acción no se puede deshacer."
        onConfirm={handleConfirmDelete}
        onCancel={() => setConfirmModal({ isOpen: false, id: null })}
      />

      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "2rem" }}>
        <h1 style={{ margin: 0, color: "white" }}>Mis Rutinas</h1>
        <button
          onClick={() => navigate("/rutinas/nueva")}
          style={{
            padding: "12px 24px",
            background: "#4CAF50",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
            fontWeight: "bold",
            fontSize: "16px",
          }}
        >
          ➕ Crear Nueva Rutina
        </button>
      </div>

      {/* Loading y error */}
      {loading && <p>Cargando rutinas...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}

      {/* Grid de cards */}
      {rutinas.length === 0 && !loading ? (
        <div style={{ textAlign: "center", padding: "3rem", color: "#999" }}>
          <p style={{ fontSize: "18px" }}>No hay rutinas creadas aún.</p>
          <p>¡Crea tu primera rutina para comenzar!</p>
        </div>
      ) : (
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fill, minmax(300px, 1fr))",
            gap: "1.5rem",
          }}
        >
          {[...rutinas]
            .sort((a, b) => a.nombre.localeCompare(b.nombre, 'es', { sensitivity: 'base' }))
            .map((r) => (
              <div
                key={r.id}
                onClick={() => navigate(`/rutinas/${r.id}`)}
                className="glass-panel"
                style={{
                  border: `2px solid ${r.es_plantilla ? "#9C27B0" : "#e0e0e0"}`,
                  borderRadius: "12px",
                  padding: "1.5rem",
                  cursor: "pointer",
                  transition: "all 0.2s ease",
                  // boxShadow: "0 2px 4px rgba(0,0,0,0.1)", // Ya lo tiene el glass-panel
                  position: "relative",
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.transform = "translateY(-4px)";
                  e.currentTarget.style.boxShadow = "0 6px 12px rgba(0,0,0,0.15)";
                  e.currentTarget.style.borderColor = r.es_plantilla ? "#9C27B0" : "#4CAF50";
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.transform = "translateY(0)";
                  e.currentTarget.style.boxShadow = "0 2px 4px rgba(0,0,0,0.1)";
                  e.currentTarget.style.borderColor = r.es_plantilla ? "#9C27B0" : "#e0e0e0";
                }}
              >
                {/* Badge para plantillas RPG */}
                {r.es_plantilla && (
                  <div style={{
                    position: "absolute",
                    top: "10px",
                    right: "10px",
                    background: "#9C27B0",
                    color: "white",
                    padding: "4px 12px",
                    borderRadius: "12px",
                    fontSize: "12px",
                    fontWeight: "bold",
                  }}>
                    🎮 {r.nivel?.toUpperCase() || "PLANTILLA"}
                  </div>
                )}

                <h3 style={{ margin: "0 0 0.5rem 0", color: "white", paddingRight: r.es_plantilla ? "120px" : "0" }}>
                  {r.nombre}
                </h3>
                <p style={{ color: "#e0e0e0", fontSize: "14px", margin: "0 0 1rem 0", minHeight: "40px" }}>
                  {r.descripcion || "Sin descripción"}
                </p>

                {/* Botones de acción - Solo mostrar para rutinas personalizadas */}
                {!r.es_plantilla && (
                  <div style={{ display: "flex", gap: "0.5rem", marginTop: "1rem" }}>
                    <button
                      onClick={(e) => handleEdit(e, r.id)}
                      style={{
                        flex: 1,
                        padding: "8px 16px",
                        background: "#2196F3",
                        color: "white",
                        border: "none",
                        borderRadius: "6px",
                        cursor: "pointer",
                        fontSize: "14px",
                        fontWeight: "500",
                      }}
                    >
                      ✏️ Editar
                    </button>
                    <button
                      onClick={(e) => handleDeleteClick(e, r.id)}
                      style={{
                        padding: "8px 16px",
                        background: "#f44336",
                        color: "white",
                        border: "none",
                        borderRadius: "6px",
                        cursor: "pointer",
                        fontSize: "14px",
                        fontWeight: "500",
                      }}
                    >
                      🗑️
                    </button>
                  </div>
                )}

                {/* Mensaje para plantillas */}
                {r.es_plantilla && (
                  <div style={{
                    marginTop: "1rem",
                    padding: "8px",
                    background: "#f3e5f5",
                    borderRadius: "6px",
                    fontSize: "13px",
                    color: "#6a1b9a",
                    textAlign: "center",
                  }}>
                    📖 Rutina de solo lectura - Click para ver detalles
                  </div>
                )}
              </div>
            ))}
        </div>
      )}
    </div>
  );
}


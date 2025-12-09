
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useEjercicios } from "../../hooks/useEjercicios";
import EjercicioModal from "../../components/Ejercicios/EjercicioModal";
import ConfirmModal from "../../components/Common/ConfirmModal";
import "../../styles/EjerciciosList.css";

export default function EjerciciosList() {
  const navigate = useNavigate();
  const [modalEjercicio, setModalEjercicio] = useState(null);
  const [confirmModal, setConfirmModal] = useState({ isOpen: false, id: null });

  const {
    ejercicios,
    cargarEjercicios,
    editarEjercicio,
    borrarEjercicio,
    loading,
    error,
  } = useEjercicios();

  // Cargar todos los ejercicios al montar
  useEffect(() => {
    cargarEjercicios();
  }, [cargarEjercicios]);

  // Filtrar solo ejercicios globales (rutina_id === null) y ordenar alfabéticamente
  const ejerciciosGlobales = ejercicios
    .filter((ej) => ej.rutina_id === null)
    .sort((a, b) => a.nombre.localeCompare(b.nombre, 'es', { sensitivity: 'base' }));

  const handleEdit = (ejercicio) => {
    setModalEjercicio(ejercicio);
  };

  const handleSaveEdit = async (data) => {
    await editarEjercicio(modalEjercicio.id, data);
    setModalEjercicio(null);
  };

  const handleDeleteClick = (id) => {
    setConfirmModal({ isOpen: true, id });
  };

  const handleConfirmDelete = async () => {
    if (confirmModal.id) {
      await borrarEjercicio(confirmModal.id);
      setConfirmModal({ isOpen: false, id: null });
    }
  };

  return (
    <div className="exercise-container">
      <ConfirmModal
        isOpen={confirmModal.isOpen}
        title="Eliminar Ejercicio"
        message="¿Estás seguro de eliminar este ejercicio? Esta acción no se puede deshacer."
        onConfirm={handleConfirmDelete}
        onCancel={() => setConfirmModal({ isOpen: false, id: null })}
      />

      <h2 className="exercise-title" style={{ color: "white" }}>Lista de Ejercicios</h2>

      {/* 🔵 BOTÓN PARA CREAR EJERCICIO */}
      <button
        className="add-exercise-btn"
        onClick={() => navigate("/ejercicios/crear")}
      >
        ➕ Crear Ejercicio
      </button>

      {loading && <p>Cargando ejercicios...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}

      <ul className="exercise-list">
        {ejerciciosGlobales.length === 0 && !loading && (
          <p>No hay ejercicios globales aún.</p>
        )}

        {ejerciciosGlobales.map((ej) => (
          <li key={ej.id} className="exercise-card">
            <div style={{ flex: 1 }}>
              <strong>
                {ej.es_predeterminado && <span title="Ejercicio predeterminado" style={{ marginRight: "6px" }}>🔒</span>}
                {ej.nombre}
              </strong>
              {ej.descripcion && (
                <p style={{ margin: "0.5rem 0", color: "white", fontSize: "14px" }}>
                  {ej.descripcion}
                </p>
              )}
            </div>

            <div style={{ display: "flex", gap: "0.5rem", alignItems: "center" }}>
              {!ej.es_predeterminado ? (
                <>
                  <button
                    onClick={() => handleEdit(ej)}
                    style={{
                      padding: "6px 12px",
                      background: "#2196F3",
                      color: "white",
                      border: "none",
                      borderRadius: "4px",
                      cursor: "pointer",
                    }}
                  >
                    ✏️ Editar
                  </button>
                  <button
                    onClick={() => handleDeleteClick(ej.id)}
                    style={{
                      padding: "6px 12px",
                      background: "#f44336",
                      color: "white",
                      border: "none",
                      borderRadius: "4px",
                      cursor: "pointer",
                    }}
                  >
                    🗑️
                  </button>
                </>
              ) : (
                <span style={{ fontSize: "12px", color: "#999", fontStyle: "italic", paddingRight: "10px" }}>
                  Protegido del sistema
                </span>
              )}
            </div>
          </li>
        ))}
      </ul>

      {/* Modal de edición */}
      {modalEjercicio && (
        <EjercicioModal
          ejercicio={modalEjercicio}
          onClose={() => setModalEjercicio(null)}
          onSave={handleSaveEdit}
        />
      )}
    </div>
  );
}


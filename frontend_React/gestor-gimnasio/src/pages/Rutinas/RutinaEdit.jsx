import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useRutinas } from "../../hooks/useRutinas";
import { useEjercicios } from "../../hooks/useEjercicios";
import DiaSemana from "../../components/Rutinas/DiaSemana";
import EjercicioModal from "../../components/Ejercicios/EjercicioModal";

export default function RutinaEdit() {
  const { id: rutinaId } = useParams();
  const navigate = useNavigate();
  const [modalEjercicio, setModalEjercicio] = useState(null);

  const { rutinas, cargarRutinas, editarRutina } = useRutinas();
  const {
    ejercicios,
    cargarEjercicios,
    agregarEjercicioARutina,
    editarEjercicio,
    borrarEjercicio,
  } = useEjercicios();

  const [ejerciciosGlobales, setEjerciciosGlobales] = useState([]);

  // Estado para edición inline de nombre y descripción
  const [isEditingInfo, setIsEditingInfo] = useState(false);
  const [editedNombre, setEditedNombre] = useState("");
  const [editedDescripcion, setEditedDescripcion] = useState("");

  // Buscar la rutina seleccionada
  const rutina = rutinas.find((r) => r.id == rutinaId);

  const [calendar, setCalendar] = useState({
    Lunes: [],
    Martes: [],
    Miércoles: [],
    Jueves: [],
    Viernes: [],
  });

  // Cargar rutinas al montar el componente
  useEffect(() => {
    cargarRutinas();
  }, []);

  // Cargar TODOS los ejercicios al montar (incluye globales y de rutinas)
  useEffect(() => {
    cargarEjercicios();
  }, [cargarEjercicios]);

  // Actualizar ejercicios globales cuando cambian los ejercicios
  useEffect(() => {
    const globales = ejercicios.filter((e) => e.rutina_id === null);
    setEjerciciosGlobales(globales);
  }, [ejercicios]);

  // Reconstruir calendario cuando cambian los ejercicios de la rutina
  useEffect(() => {
    if (ejercicios.length === 0) return;

    const base = {
      Lunes: [],
      Martes: [],
      Miércoles: [],
      Jueves: [],
      Viernes: [],
    };

    const ejerciciosDeRutina = ejercicios.filter((e) => e.rutina_id == rutinaId);

    // Debug: verificar si hay IDs duplicados
    const ids = ejerciciosDeRutina.map(e => e.id);
    const duplicados = ids.filter((id, index) => ids.indexOf(id) !== index);
    if (duplicados.length > 0) {
      console.warn("⚠️ IDs duplicados encontrados:", duplicados);
      console.log("Ejercicios de la rutina:", ejerciciosDeRutina);
    }

    ejerciciosDeRutina.forEach((ej) => {
      if (base[ej.dia_semana]) {
        base[ej.dia_semana].push(ej);
      }
    });

    setCalendar(base);
  }, [ejercicios, rutinaId]);

  // Redirigir si es una rutina plantilla
  useEffect(() => {
    if (rutina && rutina.es_plantilla) {
      alert("⚠️ Las rutinas predeterminadas no se pueden editar. Redirigiendo a vista de solo lectura...");
      navigate(`/rutinas/${rutinaId}`);
    }
  }, [rutina, navigate, rutinaId]);

  if (!rutina) return <p>Cargando rutina...</p>;

  // Handlers para edición inline
  const handleStartEdit = () => {
    setEditedNombre(rutina.nombre);
    setEditedDescripcion(rutina.descripcion || "");
    setIsEditingInfo(true);
  };

  const handleSaveInfo = async () => {
    const updated = await editarRutina(rutinaId, {
      nombre: editedNombre,
      descripcion: editedDescripcion,
    });
    if (updated) {
      setIsEditingInfo(false);
    }
  };

  const handleCancelEdit = () => {
    setIsEditingInfo(false);
    setEditedNombre("");
    setEditedDescripcion("");
  };

  const handleDragStart = (e, ejercicio) => {
    e.dataTransfer.setData("ejercicio", JSON.stringify(ejercicio));
  };

  const handleDrop = async (e, dia) => {
    e.preventDefault();
    const ejercicio = JSON.parse(e.dataTransfer.getData("ejercicio"));

    // Crear nueva instancia SIN copiar el ID del ejercicio global
    const nuevoEjercicio = {
      nombre: ejercicio.nombre,
      descripcion: ejercicio.descripcion || "",
      notas: ejercicio.notas || "",
      dia_semana: dia,
      rutina_id: parseInt(rutinaId),
      series: null,
      repeticiones: null,
      peso: null,
      // NO incluir el ID del ejercicio original - el backend asignará uno nuevo
    };

    try {
      const creado = await agregarEjercicioARutina(rutinaId, nuevoEjercicio);
      if (creado) {
        // El objeto 'creado' debe tener un ID único asignado por el backend
        setCalendar((prev) => ({
          ...prev,
          [dia]: [...prev[dia], creado],
        }));
      }
    } catch (err) {
      console.error("Error al agregar ejercicio a la rutina", err);
    }
  };

  const handleDeleteEjercicio = async (ejercicioId, dia) => {
    try {
      await borrarEjercicio(ejercicioId);
      // Actualizar el calendario removiendo el ejercicio del día correspondiente
      setCalendar((prev) => ({
        ...prev,
        [dia]: prev[dia].filter((e) => e.id !== ejercicioId),
      }));
    } catch (err) {
      console.error("Error al eliminar ejercicio", err);
    }
  };

  const allowDrop = (e) => e.preventDefault();

  return (
    <div style={{ padding: "1rem" }}>
      {/* Sección de nombre y descripción editable */}
      <div className="glass-panel" style={{ marginBottom: "1rem", padding: "1.5rem" }}>
        {!isEditingInfo ? (
          <>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
              <div style={{ flex: 1 }}>
                <h1 style={{ margin: "0 0 0.5rem 0", color: "white" }}>{rutina.nombre}</h1>
                <p style={{ color: "#e0e0e0", margin: 0 }}>
                  {rutina.descripcion || "Sin descripción"}
                </p>
              </div>
              <button
                onClick={handleStartEdit}
                style={{
                  padding: "6px 12px",
                  background: "#2196F3",
                  color: "white",
                  border: "none",
                  borderRadius: "6px",
                  cursor: "pointer",
                  fontSize: "14px",
                  fontWeight: "500",
                }}
              >
                ✏️ Editar Info
              </button>
            </div>
          </>
        ) : (
          <>
            <div style={{ marginBottom: "1rem" }}>
              <label style={{ display: "block", marginBottom: "0.5rem", fontWeight: "bold" }}>
                Nombre de la rutina:
              </label>
              <input
                type="text"
                value={editedNombre}
                onChange={(e) => setEditedNombre(e.target.value)}
                style={{
                  width: "100%",
                  padding: "6px 12px",
                  fontSize: "16px",
                  border: "2px solid #ddd",
                  borderRadius: "6px",
                }}
              />
            </div>
            <div style={{ marginBottom: "1rem" }}>
              <label style={{ display: "block", marginBottom: "0.5rem", fontWeight: "bold" }}>
                Descripción:
              </label>
              <textarea
                value={editedDescripcion}
                onChange={(e) => setEditedDescripcion(e.target.value)}
                rows={3}
                style={{
                  width: "100%",
                  padding: "6px 12px",
                  fontSize: "14px",
                  border: "2px solid #ddd",
                  borderRadius: "6px",
                  resize: "vertical",
                }}
              />
            </div>
            <div style={{ display: "flex", gap: "0.5rem" }}>
              <button
                onClick={handleSaveInfo}
                style={{
                  padding: "6px 12px",
                  background: "#4CAF50",
                  color: "white",
                  border: "none",
                  borderRadius: "6px",
                  cursor: "pointer",
                  fontSize: "14px",
                  fontWeight: "500",
                }}
              >
                ✓ Guardar
              </button>
              <button
                onClick={handleCancelEdit}
                style={{
                  padding: "6px 12px",
                  background: "#757575",
                  color: "white",
                  border: "none",
                  borderRadius: "6px",
                  cursor: "pointer",
                  fontSize: "14px",
                }}
              >
                ✕ Cancelar
              </button>
            </div>
          </>
        )}
      </div>

      <div style={{ marginBottom: "1rem", padding: "1rem 0", borderTop: "1px solid #eee", borderBottom: "1px solid #eee" }}>
        <h3 style={{ marginBottom: "1rem" }}>Ejercicios disponibles</h3>
        <ul className="glass-panel" style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fill, minmax(200px, 1fr))",
          gap: "5px",
          maxHeight: "400px",
          overflowY: "auto",
          padding: "5px",
          listStyle: "none"
        }}>
          {ejerciciosGlobales
            .filter((ej) => ej.rutina_id === null)
            .map((ej) => (
              <li
                key={ej.id}
                draggable
                onDragStart={(e) => handleDragStart(e, ej)}
                style={{
                  padding: "12px",
                  background: "white",
                  borderRadius: "6px",
                  cursor: "grab",
                  boxShadow: "0 1px 3px rgba(0,0,0,0.1)",
                  display: "flex",
                  alignItems: "center",
                  fontWeight: "500",
                  fontSize: "14px"
                }}
              >
                <span style={{ marginRight: "8px" }}>
                  {ej.es_predeterminado ? "🔒" : "🏋️"}
                </span>
                {ej.nombre}
              </li>
            ))}
        </ul>
      </div>

      {/* Calendario semanal */}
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
          <DiaSemana
            key={dia}
            dia={dia}
            ejercicios={calendar[dia]}
            onDrop={handleDrop}
            onDragOver={allowDrop}
            onEjercicioClick={setModalEjercicio}
            onDeleteEjercicio={handleDeleteEjercicio}
          />
        ))}
      </div>

      {/* Modal de edición de ejercicio */}
      {modalEjercicio && (
        <EjercicioModal
          ejercicio={modalEjercicio}
          onClose={() => setModalEjercicio(null)}
          onSave={async (data) => {
            const actualizado = await editarEjercicio(modalEjercicio.id, data);
            if (actualizado) {
              setCalendar((prev) => {
                const nuevo = { ...prev };
                nuevo[modalEjercicio.dia_semana] = nuevo[
                  modalEjercicio.dia_semana
                ].map((e) => (e.id === modalEjercicio.id ? { ...e, ...data } : e));
                return nuevo;
              });
            }
          }}
        />
      )}
    </div>
  );
}

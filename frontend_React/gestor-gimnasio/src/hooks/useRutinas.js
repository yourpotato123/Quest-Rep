import { useState, useEffect } from "react";
import {
  getRutinas,
  getRutinaById,
  createRutina,
  updateRutina,
  deleteRutina,
} from "../api/rutinasApi";

export function useRutinas() {
  const [rutinas, setRutinas] = useState([]);
  const [rutina, setRutina] = useState(null); // Para detalle
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // ================================
  // Cargar TODAS las rutinas
  // ================================
  const cargarRutinas = async () => {
    try {
      setLoading(true);
      const data = await getRutinas();
      setRutinas(data);
      setError("");
    } catch (err) {
      setError("Error al cargar las rutinas");
    } finally {
      setLoading(false);
    }
  };

  // Se ejecuta 1 sola vez
  useEffect(() => {
    cargarRutinas();
  }, []);

  // ================================
  // Obtener 1 rutina (detalle)
  // ================================
  const cargarRutina = async (id) => {
    try {
      setLoading(true);
      const data = await getRutinaById(id);
      setRutina(data);
      setError("");
    } catch (err) {
      setError("Error al cargar la rutina");
    } finally {
      setLoading(false);
    }
  };

  // ================================
  // Crear nueva rutina
  // ================================
  const crearRutina = async (rutinaData) => {
    try {
      setLoading(true);
      const nueva = await createRutina(rutinaData);
      setRutinas([...rutinas, nueva]);
      setError("");
      return nueva;
    } catch (err) {
      setError("Error al crear la rutina");
      return null;
    } finally {
      setLoading(false);
    }
  };

  // ================================
  // Editar rutina
  // ================================
  const editarRutina = async (id, rutinaData) => {
    try {
      setLoading(true);
      const updated = await updateRutina(id, rutinaData);
      setRutinas(rutinas.map((r) => (r.id === id ? updated : r)));
      setError("");
      return updated;
    } catch (err) {
      const errorMsg = err.response?.status === 403
        ? "⚠️ No se pueden editar rutinas predeterminadas"
        : "Error al editar la rutina";
      setError(errorMsg);
      alert(errorMsg);
      return null;
    } finally {
      setLoading(false);
    }
  };

  // ================================
  // Eliminar rutina
  // ================================
  const borrarRutina = async (id) => {
    try {
      setLoading(true);
      await deleteRutina(id);
      setRutinas(rutinas.filter((r) => r.id !== id));
      setError("");
    } catch (err) {
      const errorMsg = err.response?.status === 403
        ? "⚠️ No se pueden eliminar rutinas predeterminadas"
        : "Error al borrar la rutina";
      setError(errorMsg);
      alert(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  // Eliminar ejercicio de una rutina
  const quitarEjercicioDeRutina = async (rutinaId, ejercicioId) => {
    try {
      setLoading(true);
      await deleteEjercicioFromRutina(rutinaId, ejercicioId);
      // Actualizar el estado para quitar el ejercicio
      setEjercicios(ejercicios.filter((e) => e.id !== ejercicioId));
      setError("");
    } catch (err) {
      setError("Error al quitar ejercicio de la rutina");
    } finally {
      setLoading(false);
    }
  };
  // ===============================
  // Lo que el hook expone
  // ===============================
  return {
    rutinas,
    rutina,
    loading,
    error,

    cargarRutinas,
    cargarRutina,
    crearRutina,
    editarRutina,
    borrarRutina,
    quitarEjercicioDeRutina,
  };
}

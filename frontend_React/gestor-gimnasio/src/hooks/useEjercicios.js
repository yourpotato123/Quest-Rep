import { useState, useCallback } from "react";
import {
  getEjercicios,
  getEjerciciosByRutina,
  createEjercicio,
  addEjercicioToRutina,
  updateEjercicio,
  deleteEjercicio,
} from "../api/ejerciciosApi";

export function useEjercicios() {
  const [ejercicios, setEjercicios] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Obtener TODOS los ejercicios
  const cargarEjercicios = useCallback(async () => {
    try {
      setLoading(true);
      const data = await getEjercicios();
      setEjercicios(data);
      setError("");
    } catch (err) {
      setError("Error al cargar ejercicios");
    } finally {
      setLoading(false);
    }
  }, []); // no depende de nada

  // Obtener ejercicios de una rutina
  const cargarEjerciciosDeRutina = useCallback(async (rutinaId) => {
    try {
      setLoading(true);
      setEjercicios([]); // limpiar ejercicios previos
      const data = await getEjerciciosByRutina(rutinaId);
      setEjercicios(data);
      setError("");
    } catch (err) {
      setError("Error al cargar ejercicios de la rutina");
    } finally {
      setLoading(false);
    }
  }, []); // no depende de nada

  // Crear ejercicio (sin añadirlo a la lista de ejercicios inmediatamente)
  const crearEjercicio = async (ejercicioData) => {
    try {
      setLoading(true);
      const nuevo = await createEjercicio(ejercicioData);
      setError("");
      return nuevo;
    } catch (err) {
      setError("Error al crear ejercicio");
      return null;
    } finally {
      setLoading(false);
    }
  };

  // Agregar Ejercicio a Rutina
  const agregarEjercicioARutina = async (rutinaId, ejercicioData) => {
    try {
      setLoading(true);
      const nuevo = await addEjercicioToRutina(rutinaId, ejercicioData);
      setEjercicios((prev) => [...prev, nuevo]);
      return nuevo;
    } catch (err) {
      setError("Error al agregar ejercicio a rutina");
      return null;
    } finally {
      setLoading(false);
    }
  };

  // Editar ejercicio
  const editarEjercicio = async (id, ejercicioData) => {
    try {
      setLoading(true);
      const actualizado = await updateEjercicio(id, ejercicioData);
      setEjercicios(
        ejercicios.map((e) => (e.id === id ? actualizado : e))
      );
      setError("");
      return actualizado;
    } catch (err) {
      setError("Error al actualizar ejercicio");
      return null;
    } finally {
      setLoading(false);
    }
  };

  // Borrar ejercicio
  const borrarEjercicio = async (id) => {
    try {
      setLoading(true);
      await deleteEjercicio(id);
      setEjercicios(ejercicios.filter((e) => e.id !== id));
      setError("");
    } catch (err) {
      setError("Error al borrar ejercicio");
    } finally {
      setLoading(false);
    }
  };

  return {
    ejercicios,
    loading,
    error,
    cargarEjercicios,
    cargarEjerciciosDeRutina,
    crearEjercicio,
    agregarEjercicioARutina,
    editarEjercicio,
    borrarEjercicio,
  };
}

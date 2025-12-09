// src/api/rutinasApi.js
import { api } from "./axiosClient";

export const getRutinas = async () => {
  const res = await api.get("/rutinas");
  return res.data;
};

export const getRutinaById = async (id) => {
  const res = await api.get(`/rutinas/${id}`);
  return res.data;
};

export const createRutina = async (rutina) => {
  const res = await api.post("/rutinas", rutina);
  return res.data;
};

export const updateRutina = async (id, rutina) => {
  const res = await api.put(`/rutinas/${id}`, rutina);
  return res.data;
};

export const deleteRutina = async (id) => {
  const res = await api.delete(`/rutinas/${id}`);
  return res.data;
};

export const deleteEjercicioFromRutina = async (rutinaId, ejercicioId) => {
  const res = await api.delete(`/rutinas/${rutinaId}/ejercicios/${ejercicioId}`);
  return res.data;
};
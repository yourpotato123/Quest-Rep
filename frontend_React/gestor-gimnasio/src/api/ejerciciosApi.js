import { api } from "./axiosClient";

export const getEjercicios = async () => {
  const res = await api.get("/ejercicios");
  return res.data;
};

export const getEjercicioById = async (id) => {
  const res = await api.get(`/ejercicios/${id}`);
  return res.data;
};

export const getEjerciciosByRutina = async (rutinaId) => {
  const res = await api.get(`/rutinas/${rutinaId}/ejercicios`);
  return res.data;
};

export const createEjercicio = async (ejercicio) => {
  const res = await api.post("/ejercicios", ejercicio);
  return res.data;
};

export const addEjercicioToRutina = async (rutinaId, ejercicioData) => {
  const res = await api.post(`/rutinas/${rutinaId}/ejercicios`, ejercicioData);
  return res.data;
};

export const updateEjercicio = async (id, ejercicio) => {
  const res = await api.put(`/ejercicios/${id}`, ejercicio);
  return res.data;
};

export const deleteEjercicio = async (id) => {
  const res = await api.delete(`/ejercicios/${id}`);
  return res.data;
};


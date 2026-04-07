import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL;

export const recommendDiet = async (formData) => {
  const response = await axios.post(`${API_BASE}/recommend`, formData);
  return response.data;
};

export const getHistory = async (email) => {
  const response = await axios.get(`${API_BASE}/history/${email}`);
  return response.data;
};
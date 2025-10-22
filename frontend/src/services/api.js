import axios from 'axios';

// Use empty string to use relative URLs with the proxy
const API_BASE_URL = '';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const lessonsAPI = {
  getAll: () => api.get('/lessons'),
  getById: (id) => api.get(`/lessons/${id}`),
};

export const progressAPI = {
  create: (data) => api.post('/progress', data),
  getByUserId: (userId) => api.get(`/progress/${userId}`),
};

export default api;

import axios from 'axios';

// Use the same domain as the frontend but on port 8000
const API_BASE_URL = window.location.hostname === 'localhost' 
  ? 'http://localhost:8000'
  : `https://${window.location.hostname.replace('-5000.', '-8000.')}`;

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

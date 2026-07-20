import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000',
  withCredentials: true, // Crucial for signed cookie session sharing
  headers: {
    'Content-Type': 'application/json',
  }
});

// Centralized error interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // If unauthorized (401), trigger session expired handling / redirect to login
    if (error.response && error.response.status === 401) {
      if (!window.location.pathname.endsWith('/login')) {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export default api;

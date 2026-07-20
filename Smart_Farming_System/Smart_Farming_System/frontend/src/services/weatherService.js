import api from './api';

export const weatherService = {
  getLatest: async () => {
    const response = await api.get('/api/weather');
    return response.data;
  },
  getHistory: async (limit = 10) => {
    const response = await api.get('/api/weather/history', { params: { limit } });
    return response.data;
  }
};

import api from './api';

export const diseaseService = {
  uploadImage: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post('/api/images/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
    return response.data;
  },
  getImages: async (limit = 20) => {
    const response = await api.get('/api/images', { params: { limit } });
    return response.data;
  },
  getHistory: async (limit = 20) => {
    const response = await api.get('/api/diseases/history', { params: { limit } });
    return response.data;
  }
};

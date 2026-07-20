import api from './api';

export const sensorService = {
  getLatest: async (nodeId) => {
    const params = nodeId ? { node_id: nodeId } : {};
    const response = await api.get('/api/sensors/latest', { params });
    return response.data;
  },
  getHistory: async (nodeId, limit = 20) => {
    const params = { limit };
    if (nodeId) params.node_id = nodeId;
    const response = await api.get('/api/sensors/history', { params });
    return response.data;
  },
  createReading: async (readingData) => {
    const response = await api.post('/api/sensors', readingData);
    return response.data;
  }
};

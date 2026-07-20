import api from './api';

export const irrigationService = {
  getStatus: async (nodeId) => {
    const params = nodeId ? { node_id: nodeId } : {};
    const response = await api.get('/api/pump/status', { params });
    return response.data;
  },
  startPump: async (nodeId) => {
    const response = await api.post('/api/pump/start', { node_id: nodeId });
    return response.data;
  },
  stopPump: async (nodeId) => {
    const response = await api.post('/api/pump/stop', { node_id: nodeId });
    return response.data;
  }
};

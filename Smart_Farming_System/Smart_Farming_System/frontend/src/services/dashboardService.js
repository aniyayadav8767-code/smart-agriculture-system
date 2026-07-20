import api from './api';

export const dashboardService = {
  getSummary: async (nodeId) => {
    const params = nodeId ? { node_id: nodeId } : {};
    const response = await api.get('/api/dashboard', { params });
    return response.data;
  }
};

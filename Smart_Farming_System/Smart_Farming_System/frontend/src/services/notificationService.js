import api from './api';

export const notificationService = {
  getNotifications: async (unreadOnly = false, limit = 20) => {
    const params = { unread: unreadOnly, limit };
    const response = await api.get('/api/notifications', { params });
    return response.data;
  },
  markAsRead: async (notificationId) => {
    const response = await api.put(`/api/notifications/${notificationId}/read`);
    return response.data;
  }
};

import api from './axios';
import { plainApi } from './axios';

export const authAPI = {
  login: async (email, password) => {
    const response = await api.post('/auth/login/', { email, password });
    return response.data;
  },

  register: async (userData) => {
    const response = await api.post('/auth/register/', userData);
    return response.data;
  },

  refresh: async (refreshToken) => {
    // use plainApi to avoid interceptor recursion
    const response = await plainApi.post('/auth/refresh/', { refresh: refreshToken });
    return response.data;
  },

  getCurrentUser: async () => {
    const response = await api.get('/auth/me/');
    return response.data;
  },
};


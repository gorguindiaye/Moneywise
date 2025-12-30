import api from './axios';

export const transactionsAPI = {
  getAll: async (page = 1, limit = 10) => {
    const response = await api.get(`/transactions/?page=${page}&limit=${limit}`);
    return response.data;
  },

  getById: async (id) => {
    const response = await api.get(`/transactions/${id}/`);
    return response.data;
  },

  create: async (transactionData) => {
    const response = await api.post('/transactions/', transactionData);
    return response.data;
  },

  update: async (id, transactionData) => {
    const response = await api.put(`/transactions/${id}/`, transactionData);
    return response.data;
  },

  delete: async (id) => {
    const response = await api.delete(`/transactions/${id}/`);
    return response.data;
  },

  getStats: async (month, year) => {
    const response = await api.get(`/transactions/stats/?month=${month}&year=${year}`);
    return response.data;
  },
};


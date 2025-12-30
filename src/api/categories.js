import api from './axios';

export const categoriesAPI = {
  getAll: async () => {
    const response = await api.get('/categories/');
    // DRF default pagination returns { count, next, previous, results }
    // return the results array when present, otherwise return the data directly
    return Array.isArray(response.data)
      ? response.data
      : response.data.results || response.data;
  },

  create: async (categoryData) => {
    const response = await api.post('/categories/', categoryData);
    return response.data;
  },

  update: async (id, categoryData) => {
    const response = await api.put(`/categories/${id}/`, categoryData);
    return response.data;
  },

  delete: async (id) => {
    const response = await api.delete(`/categories/${id}/`);
    return response.data;
  },
};


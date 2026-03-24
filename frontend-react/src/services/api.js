import axios from 'axios';

// Get the base URL from env variables, fallback for local dev if not set
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  },
});

export const apiService = {
  /**
   * Fetch articles, optionally filtered by search term
   * @param {string} search - Optional search query
   * @returns {Promise<Array>} List of articles
   */
  getArticles: async (search = '') => {
    try {
      const params = search ? { search } : {};
      const response = await apiClient.get('/articles', { params });
      return response.data;
    } catch (error) {
      console.error('Error fetching articles:', error);
      throw error;
    }
  },

  /**
   * Trigger the backend scraping process
   * @returns {Promise<Object>} Scraping result details
   */
  triggerScrape: async () => {
    try {
      // Timeout extended for this request as scraping/AI might take a while
      const response = await apiClient.post('/scrape', {}, { timeout: 60000 });
      return response.data;
    } catch (error) {
      console.error('Error triggering scrape:', error);
      throw error;
    }
  }
};

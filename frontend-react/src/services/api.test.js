import { describe, it, expect, vi, beforeEach } from 'vitest';
import axios from 'axios';
import { apiService } from './api';

// Create a mock for the apiClient instance
const mockApiClient = vi.hoisted(() => ({
  get: vi.fn(),
  post: vi.fn(),
}));

// Mock axios.create to return our mockApiClient
vi.mock('axios', () => {
  return {
    default: {
      create: vi.fn(() => mockApiClient),
    },
  };
});

describe('apiService', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('getArticles', () => {
    it('fetches articles without search params', async () => {
      const mockData = [{ id: 1, title: 'Article 1' }];
      mockApiClient.get.mockResolvedValueOnce({ data: mockData });

      const result = await apiService.getArticles();

      expect(mockApiClient.get).toHaveBeenCalledWith('/articles', { params: {} });
      expect(result).toEqual(mockData);
    });

    it('fetches articles with search params', async () => {
      const mockData = [{ id: 1, title: 'Search Result' }];
      mockApiClient.get.mockResolvedValueOnce({ data: mockData });

      const result = await apiService.getArticles('test query');

      expect(mockApiClient.get).toHaveBeenCalledWith('/articles', { params: { search: 'test query' } });
      expect(result).toEqual(mockData);
    });

    it('throws an error when fetching fails', async () => {
      const error = new Error('Network Error');
      mockApiClient.get.mockRejectedValueOnce(error);

      await expect(apiService.getArticles()).rejects.toThrow('Network Error');
    });
  });

  describe('triggerScrape', () => {
    it('triggers the scrape endpoint successfully', async () => {
      const mockResponse = { message: 'Scraping triggered' };
      mockApiClient.post.mockResolvedValueOnce({ data: mockResponse });

      const result = await apiService.triggerScrape();

      expect(mockApiClient.post).toHaveBeenCalledWith('/scrape', {}, { timeout: 60000 });
      expect(result).toEqual(mockResponse);
    });

    it('throws an error when triggering fails', async () => {
      const error = new Error('Scrape Error');
      mockApiClient.post.mockRejectedValueOnce(error);

      await expect(apiService.triggerScrape()).rejects.toThrow('Scrape Error');
    });
  });
});

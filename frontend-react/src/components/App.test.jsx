import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi, beforeEach } from 'vitest';
import App from '../App';
import { apiService } from '../services/api';

// Mock the apiService
vi.mock('../services/api', () => ({
  apiService: {
    getArticles: vi.fn(),
    triggerScrape: vi.fn(),
  },
}));

describe('App Component', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('renders loading state initially', () => {
    apiService.getArticles.mockReturnValue(new Promise(() => {})); // unresolved promise to keep loading state
    render(<App />);
    expect(screen.getByText('Loading articles...')).toBeInTheDocument();
  });

  it('renders articles after successful fetch', async () => {
    const mockArticles = [
      { id: 1, title: 'First Article', url: 'http://test1.com' },
      { id: 2, title: 'Second Article', url: 'http://test2.com' }
    ];
    apiService.getArticles.mockResolvedValueOnce(mockArticles);

    render(<App />);

    await waitFor(() => {
      expect(screen.getByText('First Article')).toBeInTheDocument();
    });
    expect(screen.getByText('Second Article')).toBeInTheDocument();
  });

  it('renders empty state when no articles are found', async () => {
    apiService.getArticles.mockResolvedValueOnce([]);

    render(<App />);

    await waitFor(() => {
      expect(screen.getByText('No articles found')).toBeInTheDocument();
    });
  });

  it('displays an error message when fetching fails', async () => {
    apiService.getArticles.mockRejectedValueOnce(new Error('Failed fetch'));

    render(<App />);

    await waitFor(() => {
      expect(screen.getByText(/Failed to fetch articles/i)).toBeInTheDocument();
    });
  });

  it('triggers search when form is submitted', async () => {
    apiService.getArticles.mockResolvedValueOnce([]); // Initial fetch
    
    render(<App />);

    // Wait for initial fetch to finish
    await waitFor(() => {
      expect(screen.getByText('No articles found')).toBeInTheDocument();
    });

    // Mock response for search
    apiService.getArticles.mockResolvedValueOnce([{ id: 3, title: 'Search Result', url: 'http://test3.com' }]);

    const searchInput = screen.getByPlaceholderText(/Search articles/i);
    fireEvent.change(searchInput, { target: { value: 'query' } });
    
    const searchButton = screen.getByText('Search', { selector: 'button' });
    fireEvent.click(searchButton);

    await waitFor(() => {
      expect(apiService.getArticles).toHaveBeenCalledWith('query');
      expect(screen.getByText('Search Result')).toBeInTheDocument();
    });
  });

  it('triggers scrape and refreshes list', async () => {
    apiService.getArticles.mockResolvedValueOnce([]); // Initial fetch
    apiService.triggerScrape.mockResolvedValueOnce({ message: 'Scraping done' });
    
    render(<App />);

    // Wait for initial fetch
    await waitFor(() => {
      expect(screen.getByText('No articles found')).toBeInTheDocument();
    });

    // Setup mock for the refresh after scraping
    apiService.getArticles.mockResolvedValueOnce([{ id: 4, title: 'New Scraped Article', url: 'http://test4.com' }]);

    const scrapeButton = screen.getByText('Trigger Scraper');
    fireEvent.click(scrapeButton);

    expect(screen.getByText('Processing...')).toBeInTheDocument();
    expect(scrapeButton).toBeDisabled();

    await waitFor(() => {
      expect(screen.getByText('Scraping done')).toBeInTheDocument();
    });

    await waitFor(() => {
      expect(screen.getByText('New Scraped Article')).toBeInTheDocument();
    });
  });
});

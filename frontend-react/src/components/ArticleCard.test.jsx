import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import ArticleCard from './ArticleCard';

describe('ArticleCard Component', () => {
  const mockArticle = {
    id: 1,
    title: 'Test Article Title',
    summary: 'This is a test summary for the article.',
    url: 'https://example.com/article',
    published_at: '2023-10-15T12:00:00Z',
    insight: 'This is an AI generated insight.'
  };

  it('renders the article title and links to the correct URL', () => {
    render(<ArticleCard article={mockArticle} />);
    
    const titleElement = screen.getByText('Test Article Title');
    expect(titleElement).toBeInTheDocument();
    expect(titleElement.closest('a')).toHaveAttribute('href', 'https://example.com/article');
  });

  it('renders the formatted date correctly', () => {
    render(<ArticleCard article={mockArticle} />);
    // The exact string depends on the locale, but we can check if it rendered some text
    const dateText = new Date(mockArticle.published_at).toLocaleDateString();
    expect(screen.getByText(dateText)).toBeInTheDocument();
  });

  it('handles missing date gracefully', () => {
    const articleWithoutDate = { ...mockArticle, published_at: null };
    render(<ArticleCard article={articleWithoutDate} />);
    expect(screen.getByText('Unknown Date')).toBeInTheDocument();
  });

  it('renders the summary', () => {
    render(<ArticleCard article={mockArticle} />);
    expect(screen.getByText('This is a test summary for the article.')).toBeInTheDocument();
  });

  it('renders a fallback summary when summary is missing', () => {
    const articleWithoutSummary = { ...mockArticle, summary: null };
    render(<ArticleCard article={articleWithoutSummary} />);
    expect(screen.getByText('No summary available.')).toBeInTheDocument();
  });

  it('renders the insight', () => {
    render(<ArticleCard article={mockArticle} />);
    expect(screen.getByText('This is an AI generated insight.')).toBeInTheDocument();
  });

  it('renders a fallback insight when insight is missing', () => {
    const articleWithoutInsight = { ...mockArticle, insight: null };
    render(<ArticleCard article={articleWithoutInsight} />);
    expect(screen.getByText('No insight generated.')).toBeInTheDocument();
  });
});

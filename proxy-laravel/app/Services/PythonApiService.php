<?php

namespace App\Services;

use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;

class PythonApiService
{
    protected string $baseUrl;

    public function __construct()
    {
        $this->baseUrl = env('PYTHON_API_URL', 'http://backend:8000');
    }

    /**
     * Fetch articles from the Python API.
     * Optionally pass a search term.
     *
     * @param string|null $search
     * @return array
     */
    public function getArticles(?string $search = null): array
    {
        try {
            $url = $this->baseUrl . '/api/v1/articles';
            $queryParams = [];
            
            if ($search) {
                $queryParams['search'] = $search;
            }

            $response = Http::timeout(10)->get($url, $queryParams);

            if ($response->successful()) {
                return $response->json();
            }

            Log::error('Python API Error (getArticles): ' . $response->body());
            return [];
            
        } catch (\Exception $e) {
            Log::error('Python API Exception (getArticles): ' . $e->getMessage());
            return [];
        }
    }

    /**
     * Trigger the scraping process on the Python API.
     *
     * @return array
     */
    public function triggerScrape(): array
    {
        try {
            $url = $this->baseUrl . '/api/v1/scrape';
            
            // Timeout is longer because scraping + OpenAI might take a while
            $response = Http::timeout(60)->post($url);

            if ($response->successful()) {
                return [
                    'success' => true,
                    'data' => $response->json()
                ];
            }

            Log::error('Python API Error (triggerScrape): ' . $response->body());
            return [
                'success' => false,
                'message' => 'Failed to trigger scrape. Check logs.'
            ];
            
        } catch (\Exception $e) {
            Log::error('Python API Exception (triggerScrape): ' . $e->getMessage());
            return [
                'success' => false,
                'message' => 'Exception occurred during scrape: ' . $e->getMessage()
            ];
        }
    }
}

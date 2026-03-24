<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Cache;
use App\Services\PythonApiService;

class ArticleController
{
    protected PythonApiService $pythonApiService;

    public function __construct(PythonApiService $pythonApiService)
    {
        $this->pythonApiService = $pythonApiService;
    }

    /**
     * Retrieve articles from cache or fetch from Python API.
     * Cache duration is set to 5 minutes (300 seconds).
     */
    public function index(Request $request)
    {
        $search = $request->query('search');
        
        // Define cache key based on search parameter to cache different searches separately
        $cacheKey = 'articles_' . ($search ? md5($search) : 'all');
        $cacheTTL = 300; // 5 minutes in seconds

        $articles = Cache::remember($cacheKey, $cacheTTL, function () use ($search) {
            return $this->pythonApiService->getArticles($search);
        });

        return response()->json($articles);
    }

    /**
     * Trigger manual scrape on Python API and invalidate cache.
     */
    public function scrape()
    {
        $result = $this->pythonApiService->triggerScrape();

        if ($result['success']) {
            // Invalidate the base articles cache so the next request gets fresh data
            Cache::forget('articles_all');
            
            // Note: If you want to clear all searched caches, you'd need to use tags (if supported by driver)
            // or flush entirely, but for this test, clearing the main list is usually enough.
            
            return response()->json([
                'message' => 'Scraping successful. Cache invalidated.',
                'python_response' => $result['data']
            ], 200);
        }

        return response()->json([
            'error' => $result['message']
        ], 500);
    }
}

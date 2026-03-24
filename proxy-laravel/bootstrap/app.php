<?php

use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        api: __DIR__.'/../routes/api.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
    )
    ->withMiddleware(function (Middleware $middleware) {
        // Register any necessary middleware here (e.g., CORS)
        $middleware->validateCsrfTokens(except: [
            '*' // Disable CSRF for API proxy test
        ]);
    })
    ->withExceptions(function (Exceptions $exceptions) {
        //
    })->create();

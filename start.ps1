# OST Email Viewer - Windows Startup Script
# This script helps you start both backend and frontend servers

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   OST Email Viewer - Startup Script" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Get the script directory
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] $pythonVersion found" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

# Check if Node.js is installed
Write-Host "Checking Node.js installation..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    Write-Host "[OK] Node.js $nodeVersion found" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Node.js not found. Please install Node.js 16 or higher." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Starting Backend (Flask)..." -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Cyan

# Start backend in a new window
$backendPath = Join-Path $scriptPath "backend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", @"
    cd '$backendPath'
    Write-Host 'Activating virtual environment...' -ForegroundColor Yellow
    if (Test-Path '.\venv\Scripts\Activate.ps1') {
        .\venv\Scripts\Activate.ps1
        Write-Host '[OK] Virtual environment activated' -ForegroundColor Green
    } else {
        Write-Host '[INFO] Virtual environment not found. Creating...' -ForegroundColor Yellow
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        Write-Host 'Installing dependencies...' -ForegroundColor Yellow
        pip install -r requirements.txt
    }
    Write-Host ''
    Write-Host '================================================' -ForegroundColor Cyan
    Write-Host 'Starting Flask Server on http://localhost:5000' -ForegroundColor Green
    Write-Host '================================================' -ForegroundColor Cyan
    Write-Host ''
    python app.py
"@

Write-Host "[OK] Backend terminal opened" -ForegroundColor Green
Write-Host ""

# Wait a moment for backend to start
Start-Sleep -Seconds 3

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Starting Frontend (React + Vite)..." -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Cyan

# Start frontend in a new window
$frontendPath = Join-Path $scriptPath "frontend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", @"
    cd '$frontendPath'
    if (-not (Test-Path '.\node_modules')) {
        Write-Host 'Installing npm dependencies...' -ForegroundColor Yellow
        npm install
        Write-Host '[OK] Dependencies installed' -ForegroundColor Green
    }
    Write-Host ''
    Write-Host '================================================' -ForegroundColor Cyan
    Write-Host 'Starting Vite Dev Server on http://localhost:5173' -ForegroundColor Green
    Write-Host '================================================' -ForegroundColor Cyan
    Write-Host ''
    npm run dev
"@

Write-Host "[OK] Frontend terminal opened" -ForegroundColor Green
Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "[SUCCESS] Application Starting!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend will be available at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Frontend will be available at: http://localhost:5173" -ForegroundColor Cyan
Write-Host ""
Write-Host "Please wait a few moments for both servers to start..." -ForegroundColor Yellow
Write-Host "Then open http://localhost:5173 in your browser" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to exit this window..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

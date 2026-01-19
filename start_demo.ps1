# Start DBL Demo Stack and open Browser
Write-Host "Starting DBL Demo Stack..." -ForegroundColor Cyan

# 1. Start Docker Stack
docker compose up -d --remove-orphans

Write-Host "Waiting for services to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

# 2. Open Browser Tabs
Write-Host "Opening Gateway (Swagger UI)..."
Start-Process "http://localhost:8010/docs"

Write-Host "Opening Observer (Swagger UI)..."
Start-Process "http://localhost:8020/docs"

Write-Host "Opening Chat Client..."
Start-Process "http://localhost:5173"

Write-Host "Demo is running!" -ForegroundColor Green
Write-Host "To stop: docker compose down" -ForegroundColor Gray

# Optional: Attach logs if user wants to see what happens
# docker compose logs -f

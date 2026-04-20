# Railway Asset Detection Streamlit App Launcher for Windows

Write-Host "🚆 Railway Asset Detection & Height Estimation UI" -ForegroundColor Cyan
Write-Host "=================================================" -ForegroundColor Cyan
Write-Host ""

# Check if model exists
Write-Host "📊 Checking model..." -ForegroundColor Yellow
if (-Not (Test-Path "model.pth")) {
    Write-Host "❌ Model file 'model.pth' not found!" -ForegroundColor Red
    Write-Host "Please train the model first:" -ForegroundColor Yellow
    Write-Host "  python src\train.py --data_dir dataset --epochs 25 --model_path model.pth" -ForegroundColor Green
    exit 1
}
Write-Host "✅ Model found" -ForegroundColor Green

# Check if streamlit is installed
Write-Host "📦 Checking Streamlit..." -ForegroundColor Yellow
try {
    python -c "import streamlit; print('ok')" | Out-Null
    Write-Host "✅ Streamlit installed" -ForegroundColor Green
} catch {
    Write-Host "❌ Streamlit not found. Install with: pip install streamlit" -ForegroundColor Red
    exit 1
}

# Launch app
Write-Host ""
Write-Host "🚀 Launching Streamlit app..." -ForegroundColor Cyan
Write-Host "The app will open at: http://localhost:8501" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop" -ForegroundColor Yellow
Write-Host ""

python -m streamlit run app.py

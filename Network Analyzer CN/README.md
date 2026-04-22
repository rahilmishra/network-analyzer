# Network Analyzer

A comprehensive web application that analyzes third-party network requests from websites, helping users understand privacy and security implications.

## 🚀 Quick Start

### One-Click Launch (Recommended)
**Double-click `deploy.bat`** - automatically handles everything!

### Manual Launch
```bash
# Terminal 1: Backend
python backend.py

# Terminal 2: Frontend
python -m http.server 8002
```

## 🌐 Access

- **Local:** `http://localhost:8002/`
- **Mobile/Network:** `http://[YOUR_IP]:8002/`

## ✨ Features

- 🔍 **Real-time Network Analysis** - Captures all third-party requests
- 📊 **Privacy & Security Scoring** - Risk assessment for each service
- 📱 **Mobile-Friendly** - Works on all devices
- 🚀 **Deployment-Ready** - Works on servers and cloud platforms
- ⚡ **Fast Scanning** - Optimized for performance

## 🛠️ Technical Stack

- **Backend:** FastAPI + Playwright (Python)
- **Frontend:** Vanilla JavaScript + HTML/CSS
- **Browser Automation:** Chromium via Playwright
- **Deployment:** Cross-platform compatibility

## 📁 Project Structure

```
├── backend.py          # FastAPI server with Playwright scanning
├── script.js           # Frontend logic and API calls
├── style.css           # UI styling
├── index.html          # Main web interface
├── deploy.bat          # One-click deployment script
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🔧 Configuration

### Ports
- Backend API: `8003`
- Frontend Server: `8002`

### Environment Variables
- `PLAYWRIGHT_BROWSERS_PATH`: Browser cache location
- Backend automatically detects network vs localhost

## 🐛 Troubleshooting

### "Backend connection failed"
```bash
# Make sure backend is running
python backend.py

# Check health endpoint
curl http://localhost:8003/health
```

### "Browser launch failed"
```bash
# Install Playwright browsers
playwright install chromium
```

### Port conflicts
Edit ports in:
- `backend.py` (line with `port=8003`)
- `script.js` (BACKEND_URL configuration)

## 🚀 Deployment

### Local Server
```bash
./deploy.bat  # Windows
# OR
pip install -r requirements.txt
playwright install chromium
python backend.py
```

### Cloud/Server Deployment
1. Install dependencies: `pip install -r requirements.txt`
2. Install browsers: `playwright install chromium`
3. Set environment: `export PLAYWRIGHT_BROWSERS_PATH=/tmp/pw-browsers`
4. Run: `python backend.py`

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
RUN playwright install chromium
COPY . .
EXPOSE 8003
CMD ["python", "backend.py"]
```

## 📊 API Endpoints

- `GET /health` - Health check
- `GET /scan?url=...` - Scan website for network requests

## 🔒 Security Notes

- CORS enabled for cross-origin requests
- Input validation on URLs
- Timeout protection against hanging requests
- Sandboxed browser execution

## 📈 Performance

- Optimized browser launch arguments
- Request limiting (100 max results)
- 30-second page load timeout
- Efficient memory management

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Test on multiple environments
4. Submit pull request

## 📄 License

MIT License - feel free to use and modify!

---

**Built with ❤️ for web privacy awareness**
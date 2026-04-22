from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import logging
import os
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Network Analyzer API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Network Analyzer Backend"}

# Install Playwright browsers if not present (for deployment)
try:
    logger.info("Installing Playwright browsers...")
    os.system("playwright install chromium --yes")
    logger.info("Playwright browsers installed successfully")
except Exception as e:
    logger.warning(f"Playwright install failed: {e}")

@app.get("/scan")
def scan(url: str):
    results = []
    logger.info(f"Scanning URL: {url}")

    try:
        # Validate URL
        if not url.startswith(('http://', 'https://')):
            return {"error": "URL must start with http:// or https://"}

        # Set environment variables for better deployment compatibility
        os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '0')

        with sync_playwright() as p:
            # Try different launch options for deployment compatibility
            try:
                browser = p.chromium.launch(
                    headless=True,
                    args=[
                        '--no-sandbox',
                        '--disable-setuid-sandbox',
                        '--disable-dev-shm-usage',
                        '--disable-accelerated-2d-canvas',
                        '--no-first-run',
                        '--no-zygote',
                        '--disable-gpu',
                        '--disable-web-security',
                        '--disable-features=VizDisplayCompositor'
                    ]
                )
                logger.info("Browser launched successfully with deployment args")
            except Exception as launch_error:
                logger.warning(f"Deployment launch failed: {launch_error}, trying fallback...")
                # Fallback for Windows/local development
                browser = p.chromium.launch(headless=True)
                logger.info("Browser launched with fallback method")

            page = browser.new_page()

            # Capture every network request
            def handle_request(request):
                try:
                    domain = urlparse(request.url).netloc
                    if domain:  # Only add if domain exists
                        results.append({
                            "url": request.url,
                            "domain": domain
                        })
                except:
                    pass  # Skip malformed URLs

            page.on("request", handle_request)

            # Open website with error handling
            try:
                page.goto(url, timeout=30000, wait_until="domcontentloaded")
                logger.info(f"Successfully loaded page: {url}")
            except Exception as nav_error:
                logger.error(f"Failed to load page {url}: {nav_error}")
                browser.close()
                return {"error": f"Failed to load page: {str(nav_error)}"}

            # Wait a bit to capture late requests (ads, trackers)
            page.wait_for_timeout(2000)
            logger.info(f"Captured {len(results)} network requests")

            browser.close()

        return {
            "total_requests": len(results),
            "resources": results[:100],  # Limit to 100 results
            "status": "success"
        }

    except Exception as e:
        logger.error(f"Backend error: {str(e)}")
        return {"error": f"Backend error: {str(e)}"}

if __name__ == "__main__":
    logger.info("Starting Network Analyzer Backend Server...")
    uvicorn.run(app, host="0.0.0.0", port=8003, log_level="info")
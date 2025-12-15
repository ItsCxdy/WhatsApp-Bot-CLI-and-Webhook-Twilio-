# main.py
import uvicorn
from app.server import app
from app.config import settings
import sys

# We will use the HOST and PORT from our config.py
if __name__ == "__main__":
    print(f"Starting WhatsApp Webhook server...")
    print(f"Access health check at http://{settings.HOST}:{settings.PORT}/")
    
    try:
        # Start the Uvicorn server
        uvicorn.run(
            app,
            host=settings.HOST,
            port=settings.PORT,
            log_level="info"
        )
    except Exception as e:
        print(f"FATAL SERVER ERROR: Could not start Uvicorn server. Details: {e}", file=sys.stderr)
        sys.exit(1)
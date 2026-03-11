from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="Care Home Assistant",
    description="A comprehensive caregiving assistance application",
    version="1.0.0"
)


@app.get("/health")
async def health_check():
    """
    Health check endpoint that returns the status and current timestamp.

    Returns:
        dict: A dictionary containing the health status and timestamp in ISO format
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }

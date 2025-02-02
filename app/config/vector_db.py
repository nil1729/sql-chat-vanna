import os

qdrant_config = {
    "host": str(os.getenv("QDRANT_HOST", "localhost")),
    "port": int(os.getenv("QDRANT_PORT", "6333")),
    "api_key": str(os.getenv("QDRANT_API_KEY", None)),
    "https": bool(os.getenv("QDRANT_TLS_ENABLED", False)),
}

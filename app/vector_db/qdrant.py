from qdrant_client import QdrantClient
from typing import Dict, Any

from app.vector_db.abstract import VectorDB


class QdrantVectorDB(VectorDB):
    def __init__(self, config: Dict[str, Any]) -> None:
        host = config.get("host")
        port = config.get("port")
        api_key = config.get("api_key")
        https = config.get("https")
        self.client = QdrantClient(host=host, port=port, api_key=api_key, https=https)

    def get_client(self):
        return self.client

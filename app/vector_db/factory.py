from app.config import qdrant_config
from app.vector_db.qdrant import QdrantVectorDB


class VectorDBFactory:
    @staticmethod
    def get_vector_db(db_type: str, config: dict = None):
        if db_type == "qdrant":
            return QdrantVectorDB(qdrant_config).get_client()
        else:
            raise ValueError(f"Unsupported vector DB type: {db_type}")

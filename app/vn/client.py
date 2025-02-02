from vanna.qdrant import Qdrant_VectorStore
from vanna.google import GoogleGeminiChat

from app.vector_db import VectorDBFactory
from app.datasource import DataSourceFactory


class VannaClient(Qdrant_VectorStore, GoogleGeminiChat):
    __vector_db = "qdrant"
    __datasource = "trino"

    def __init__(self, config=None):
        Qdrant_VectorStore.__init__(
            self, config={"client": VectorDBFactory.get_vector_db(self.__vector_db)}
        )
        GoogleGeminiChat.__init__(self, config=config)
        self.run_sql = DataSourceFactory.get_db(self.__datasource)
        self.run_sql_is_set = True


vn = VannaClient(config={})

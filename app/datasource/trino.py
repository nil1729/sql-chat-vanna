import pandas as pd
from sqlalchemy import create_engine

from app.datasource.abstract import DataSource
from app.config import trino_config as config
from app.util import generate_sqlalchemy_url


class TrinoDataSource(DataSource):
    __driver = "trino"

    def __init__(self):
        super().__init__()
        sqlalchemy_url = generate_sqlalchemy_url(driver=self.__driver, config=config)
        self.engine = create_engine(sqlalchemy_url)

    def get_run_sql(self):
        return lambda sql: pd.read_sql_query(sql, self.engine)

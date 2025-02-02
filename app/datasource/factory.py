from app.datasource.postgres import PostgresDataSource
from app.datasource.trino import TrinoDataSource


class DataSourceFactory:
    @staticmethod
    def get_db(db_type: str):
        if db_type == "postgres":
            return PostgresDataSource().get_run_sql()
        elif db_type == "trino":
            return TrinoDataSource().get_run_sql()
        else:
            raise ValueError(f"Unsupported datasource type: {db_type}")

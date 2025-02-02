from abc import ABC, abstractmethod


class DataSource(ABC):
    @abstractmethod
    def get_run_sql(self):
        pass

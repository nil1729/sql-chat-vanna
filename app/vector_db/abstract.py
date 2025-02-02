from abc import ABC, abstractmethod


class VectorDB(ABC):
    @abstractmethod
    def get_client(self):
        pass

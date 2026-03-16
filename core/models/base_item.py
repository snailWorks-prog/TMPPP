from abc import ABC, abstractmethod
from datetime import date
from typing import Optional

class BaseItem(ABC):

    
    @abstractmethod
    def get_id(self) -> Optional[int]:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def mark_completed(self, complete_date: date) -> None:
        pass

    @abstractmethod
    def clone(self) -> 'BaseItem':
        pass

    @abstractmethod
    def get_type(self) -> str:
        pass

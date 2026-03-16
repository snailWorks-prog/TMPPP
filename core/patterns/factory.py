from typing import Any

from core.models.base_item import BaseItem
from core.models.habit import Habit
from core.models.task import Task

class ItemFactory:
    
    @staticmethod
    def create_item(item_type: str, **kwargs: Any) -> BaseItem:
        if item_type == 'habit':
            return Habit(**kwargs)
        elif item_type == 'task':
            return Task(**kwargs)
        else:
            raise ValueError(f"Unknown item type: {item_type}")

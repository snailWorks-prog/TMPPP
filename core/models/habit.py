import copy
from dataclasses import dataclass
from datetime import date
from typing import Optional

from core.models.base_item import BaseItem

@dataclass
class Habit(BaseItem):
    id: Optional[int]
    name: str
    schedule: str
    reminder_time: str
    goal_days: int
    created_date: date

    def get_id(self) -> Optional[int]:
        return self.id

    def get_name(self) -> str:
        return self.name

    def mark_completed(self, complete_date: date) -> None:
        pass

    def clone(self) -> 'BaseItem':
        cloned_habit = copy.deepcopy(self)
        cloned_habit.id = None
        return cloned_habit

    def get_type(self) -> str:
        return "habit"

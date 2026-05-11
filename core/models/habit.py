import copy
from dataclasses import dataclass
from core.patterns.state import TaskContext, TodoState, InProgressState, DoneState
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
    completed: bool = False
    state_name: str = "Todo"

    def get_id(self) -> Optional[int]:
        return self.id

    def get_name(self) -> str:
        return self.name

    def get_context(self) -> 'TaskContext':
        from core.patterns.state import TaskContext, TodoState, InProgressState, DoneState
        ctx = TaskContext()
        if self.state_name == "InProgress":
            ctx.set_state(InProgressState())
        elif self.state_name == "Done":
            ctx.set_state(DoneState())
        else:
            ctx.set_state(TodoState())
        return ctx

    def mark_completed(self, complete_date=None) -> None:
        self.completed = True
        self.state_name = "Done"

    def clone(self) -> 'BaseItem':
        cloned_habit = copy.deepcopy(self)
        cloned_habit.id = None
        return cloned_habit

    def get_type(self) -> str:
        return "habit"

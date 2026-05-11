import copy
from dataclasses import dataclass
from datetime import date
from typing import Optional
from core.models.base_item import BaseItem
from core.patterns.state import TaskContext, TodoState, InProgressState, DoneState

@dataclass
class Task(BaseItem):

    id: Optional[int]
    name: str
    due_date: date
    priority: str
    completed: bool
    created_date: date
    state_name: str = "Todo"

    def get_id(self) -> Optional[int]:
        return self.id

    def get_name(self) -> str:
        return self.name

    def mark_completed(self, complete_date: date) -> None:
        self.completed = True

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

    def clone(self) -> 'BaseItem':
        cloned_task = copy.deepcopy(self)
        cloned_task.id = None
        return cloned_task

    def get_type(self) -> str:
        return "task"

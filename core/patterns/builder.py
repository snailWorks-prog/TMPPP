from abc import ABC, abstractmethod
from datetime import date
from typing import Optional

from core.models.base_item import BaseItem
from core.models.habit import Habit
from core.models.task import Task

class ItemBuilder(ABC):
    
    @abstractmethod
    def reset(self) -> None:
        pass
        
    @abstractmethod
    def set_name(self, name: str) -> 'ItemBuilder':
        pass
        
    @abstractmethod
    def build(self) -> BaseItem:
        pass

class HabitBuilder(ItemBuilder):
    
    def __init__(self) -> None:
        self._habit: Optional[Habit] = None
        self.reset()
        
    def reset(self) -> None:
        """Reset the inner habit instance."""
        self._habit = Habit(
            id=None,
            name="",
            schedule="daily",
            reminder_time="09:00",
            goal_days=21,
            created_date=date.today()
        )

    def set_name(self, name: str) -> 'HabitBuilder':
        self._habit.name = name
        return self

    def set_schedule(self, schedule: str) -> 'HabitBuilder':
        self._habit.schedule = schedule
        return self
        
    def set_reminder(self, time: str) -> 'HabitBuilder':
        self._habit.reminder_time = time
        return self
        
    def set_goal(self, days: int) -> 'HabitBuilder':
        self._habit.goal_days = days
        return self

    def build(self) -> Habit:
        if not self._habit.name:
            raise ValueError("Habit name cannot be empty.")
        built_habit = self._habit
        self.reset() # Сброс состояния после создания (для нового объекта)
        return built_habit

class TaskBuilder(ItemBuilder):
    
    def __init__(self) -> None:
        self._task: Optional[Task] = None
        self.reset()
        
    def reset(self) -> None:
        self._task = Task(
            id=None,
            name="",
            due_date=date.today(),
            priority="medium",
            completed=False,
            created_date=date.today()
        )

    def set_name(self, name: str) -> 'TaskBuilder':
        self._task.name = name
        return self

    def set_due_date(self, due_date: date) -> 'TaskBuilder':
        self._task.due_date = due_date
        return self
        
    def set_priority(self, priority: str) -> 'TaskBuilder':
        self._task.priority = priority
        return self

    def build(self) -> Task:
        if not self._task.name:
            raise ValueError("Task name cannot be empty.")
        built_task = self._task
        self.reset() # Сброс состояния после создания
        return built_task

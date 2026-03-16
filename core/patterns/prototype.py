from datetime import date
from typing import Dict

from core.models.base_item import BaseItem
from core.models.habit import Habit
from core.models.task import Task

class PrototypeRegistry:

    
    def __init__(self) -> None:
        self._registry: Dict[str, BaseItem] = {}
        
    def add_prototype(self, key: str, item: BaseItem) -> None:
        self._registry[key] = item
        
    def get_prototype(self, key: str) -> BaseItem:
        if key not in self._registry:
            raise KeyError(f"Prototype with key '{key}' not found in registry.")
        # Обязательно возвращаем клон, а не оригинал!
        return self._registry[key].clone()
        
    def remove_prototype(self, key: str) -> None:
        if key in self._registry:
            del self._registry[key]
            
    def load_default_prototypes(self) -> None:
        # Базовый шаблон для привычки чтения
        reading_habit = Habit(
            id=None,
            name="Чтение книг",
            schedule="daily",
            reminder_time="20:00",
            goal_days=30,
            created_date=date.today()
        )
        self.add_prototype("reading_template", reading_habit)
        
        # Базовый шаблон для задачи оплаты счетов
        bills_task = Task(
            id=None,
            name="Оплатить счета",
            due_date=date.today(),
            priority="high",
            completed=False,
            created_date=date.today()
        )
        self.add_prototype("bills_template", bills_task)

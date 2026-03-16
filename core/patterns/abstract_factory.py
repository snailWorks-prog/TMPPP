from abc import ABC, abstractmethod
from datetime import date
from typing import List

from core.models.base_item import BaseItem
from core.patterns.factory import ItemFactory

class PresetFactory(ABC):

    @abstractmethod
    def create_presets(self) -> List[BaseItem]:
        pass

class StudyPresetFactory(PresetFactory):
    def create_presets(self) -> List[BaseItem]:
        return [
            ItemFactory.create_item(
                item_type='habit',
                id=None,
                name='Read a technical article',
                schedule='daily',
                reminder_time='19:00',
                goal_days=30,
                created_date=date.today()
            ),
            ItemFactory.create_item(
                item_type='task',
                id=None,
                name='Finish programming assignment',
                due_date=date.today(),
                priority='high',
                completed=False,
                created_date=date.today()
            )
        ]

class HealthPresetFactory(PresetFactory):
    def create_presets(self) -> List[BaseItem]:
        return [
            ItemFactory.create_item(
                item_type='habit',
                id=None,
                name='Drink 2L of water',
                schedule='daily',
                reminder_time='09:00',
                goal_days=30,
                created_date=date.today()
            ),
            ItemFactory.create_item(
                item_type='habit',
                id=None,
                name='Morning stretching',
                schedule='daily',
                reminder_time='07:30',
                goal_days=30,
                created_date=date.today()
            )
        ]

class ProductivityPresetFactory(PresetFactory):
    def create_presets(self) -> List[BaseItem]:
        return [
            ItemFactory.create_item(
                item_type='task',
                id=None,
                name='Plan the week',
                due_date=date.today(),
                priority='high',
                completed=False,
                created_date=date.today()
            ),
            ItemFactory.create_item(
                item_type='habit',
                id=None,
                name='Inbox Zero',
                schedule='daily',
                reminder_time='18:00',
                goal_days=21,
                created_date=date.today()
            )
        ]

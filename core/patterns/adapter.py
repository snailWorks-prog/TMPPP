from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

from core.models.base_item import BaseItem


class StorageAdapter(ABC):

    @abstractmethod
    def save_item(self, item: BaseItem) -> int:
        pass
    
    @abstractmethod
    def get_item(self, item_id: int) -> Optional[BaseItem]:
        pass
    
    @abstractmethod
    def save_log(self, item_id: int, date: str) -> None:
        pass


class SQLiteStorageAdapter(StorageAdapter):

    
    def __init__(self):
        self._db_items: Dict[int, BaseItem] = {}
        self._db_logs: list = []  # Хранит логи в виде словарей
        self._db_projects: Dict[int, 'Project'] = {}
        
    def save_item(self, item: BaseItem) -> int:

        fake_id = len(self._db_items) + 1
        
        # Если у элемента нет ID, пробуем его задать
        if hasattr(item, 'id'):
            item.id = fake_id
            
        self._db_items[fake_id] = item
        print(f"[StorageAdapter] Элемент '{item.get_name()}' сохранён с ID={fake_id}.")
        return fake_id
        
    def get_item(self, item_id: int) -> Optional[BaseItem]:
        item = self._db_items.get(item_id)
        if item:
            print(f"[StorageAdapter] Элемент с ID={item_id} успешно извлечён.")
        else:
            print(f"[StorageAdapter] Элемент с ID={item_id} не найден.")
        return item
        
    def save_log(self, item_id: int, date: str) -> None:
        log_entry = {"item_id": item_id, "date": date}
        self._db_logs.append(log_entry)
        print(f"[StorageAdapter] Сохранён лог: {log_entry}")

    def save_project(self, project) -> int:
        fake_id = len(self._db_projects) + 1
        project.id = fake_id
        self._db_projects[fake_id] = project
        print(f"[StorageAdapter] Проект '{project.get_name()}' сохранён с ID={fake_id}.")
        return fake_id

    def get_project(self, project_id: int):
        project = self._db_projects.get(project_id)
        if project:
            print(f"[StorageAdapter] Проект ID={project_id} извлечён.")
        else:
            print(f"[StorageAdapter] Проект ID={project_id} не найден.")
        return project

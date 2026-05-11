from datetime import date
from typing import List, Optional

from core.models.base_item import BaseItem


class Project(BaseItem):

    def __init__(self, name: str):
        self.id: Optional[int] = None
        self.name: str = name
        self._children: List[BaseItem] = []
        
    def add(self, item: BaseItem) -> None:

        if item not in self._children:
            self._children.append(item)
            
    def remove(self, item: BaseItem) -> None:
        if item in self._children:
            self._children.remove(item)
            
    def get_id(self) -> Optional[int]:
        return self.id
        
    def get_name(self) -> str:
        return self.name
        
    def mark_completed(self, complete_date: date) -> None:
        for child in self._children:
            child.mark_completed(complete_date)
            
    def clone(self) -> 'BaseItem':
        cloned_project = Project(self.name)
        # Глубокое копирование потомков через их собственный метод clone
        for child in self._children:
            cloned_project.add(child.clone())
        return cloned_project
        
    def get_type(self) -> str:
        return "project"

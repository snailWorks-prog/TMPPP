from datetime import date
from typing import Optional

from core.models.base_item import BaseItem


class ItemDecorator(BaseItem):

    def __init__(self, wrapper: BaseItem):
        self._wrapper = wrapper
        
    def get_id(self) -> Optional[int]:
        return self._wrapper.get_id()
        
    def get_name(self) -> str:
        return self._wrapper.get_name()
    
    def mark_completed(self, complete_date: date) -> None:
        self._wrapper.mark_completed(complete_date)
        
    def clone(self) -> 'BaseItem':

        cloned_wrapper = self._wrapper.clone()
        return ItemDecorator(cloned_wrapper)

    def __getattr__(self, name):
        return getattr(self._wrapper, name)

    def __setattr__(self, name, value):
        if name in ('_wrapper', '_reward'):
            super().__setattr__(name, value)
        else:
            setattr(self._wrapper, name, value)
        
    def get_type(self) -> str:
        return self._wrapper.get_type()


class RewardDecorator(ItemDecorator):

    def __init__(self, wrapper: BaseItem, reward: str):
        super().__init__(wrapper)
        self._reward = reward
        
    def get_reward(self) -> str:

        return self._reward
        
    def get_name(self) -> str:

        return f"{self._wrapper.get_name()} [Награда: {self._reward}]"

    def clone(self) -> 'BaseItem':

        cloned_wrapper = self._wrapper.clone()
        return RewardDecorator(cloned_wrapper, self._reward)

    def __getattr__(self, name):
        return getattr(self._wrapper, name)

    def __setattr__(self, name, value):
        if name in ('_wrapper', '_reward'):
            super().__setattr__(name, value)
        else:
            setattr(self._wrapper, name, value)

from abc import ABC, abstractmethod
from typing import List, Dict, Union


class ProgressStrategy(ABC):

    
    @abstractmethod
    def calculate(self, history: List[bool]) -> Dict[str, Union[float, int]]:
        pass


class PercentageStrategy(ProgressStrategy):

    
    def calculate(self, history: List[bool]) -> Dict[str, Union[float, int]]:
        if not history:
            return {'percentage': 0.0}
            
        completed = sum(1 for item in history if item)
        total = len(history)
        percentage = (completed / total) * 100
        return {'percentage': round(percentage, 2)}


class StreakStrategy(ProgressStrategy):

    
    def calculate(self, history: List[bool]) -> Dict[str, Union[float, int]]:

        current_streak = 0
        for item in reversed(history):
            if item:
                current_streak += 1
            else:
                break
        return {'current_streak': current_streak}

4
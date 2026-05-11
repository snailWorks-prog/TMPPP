from abc import ABC, abstractmethod
from typing import List


class Command(ABC):
    
    @abstractmethod
    def execute(self) -> None:
        pass
        
    @abstractmethod
    def undo(self) -> None:
        pass


class MarkTaskCompletedCommand(Command):

    def __init__(self, task_dict: dict):
        self._task_dict = task_dict
        
    def execute(self) -> None:
        self._task_dict["completed"] = True
        print(f"[Command] Задача '{self._task_dict.get('name', 'Unknown')}' отмечена как выполненная.")
        
    def undo(self) -> None:
        self._task_dict["completed"] = False
        print(f"[Command] Выполнение задачи '{self._task_dict.get('name', 'Unknown')}' отменено.")


class CommandHistory:

    
    def __init__(self):
        self._history: List[Command] = []
        
    def execute_command(self, command: Command) -> None:
        command.execute()
        self._history.append(command)
        
    def undo(self) -> None:
        if not self._history:
            print("[CommandHistory] Нет действий для отмены.")
            return
            
        # Забираем из стека (LIFO)
        command = self._history.pop()
        command.undo()

from abc import ABC, abstractmethod


class TaskState(ABC):

    @abstractmethod
    def start(self, context: 'TaskContext') -> None:

        pass
        
    @abstractmethod
    def complete(self, context: 'TaskContext') -> None:

        pass
        
    @abstractmethod
    def get_name(self) -> str:

        pass


class TodoState(TaskState):

    
    def start(self, context: 'TaskContext') -> None:
        print("[State] Задача начата. Переход в InProgressState.")
        context.set_state(InProgressState())
        
    def complete(self, context: 'TaskContext') -> None:
        raise ValueError("Нельзя завершить задачу, не начав ее (из Todo).")
        
    def get_name(self) -> str:
        return "Todo"


class InProgressState(TaskState):

    
    def start(self, context: 'TaskContext') -> None:
        print("[State] Задача уже в работе.")
        
    def complete(self, context: 'TaskContext') -> None:
        print("[State] Задача выполнена. Переход в DoneState.")
        context.set_state(DoneState())
        
    def get_name(self) -> str:
        return "InProgress"


class DoneState(TaskState):

    
    def start(self, context: 'TaskContext') -> None:
        print("[State] Ошибка: Задача уже завершена.")
        
    def complete(self, context: 'TaskContext') -> None:
        print("[State] Ошибка: Задача уже завершена.")
        
    def get_name(self) -> str:
        return "Done"


class TaskContext:

    
    def __init__(self):
        # Начальное состояние по умолчанию - Todo
        self.state: TaskState = TodoState()
        
    def set_state(self, state: TaskState) -> None:

        self.state = state
        
    def start_task(self) -> None:

        self.state.start(self)
        
    def complete_task(self) -> None:

        self.state.complete(self)

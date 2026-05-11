from abc import ABC, abstractmethod
from typing import List, Optional

class Observer(ABC):
    @abstractmethod
    def update(self, subject: 'Subject') -> None:
        pass

class Subject:
    def __init__(self):
        self._observers: List[Observer] = []
        self.last_event: Optional[str] = None
        self.last_item_name: Optional[str] = None

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self) -> None:
        for observer in self._observers:
            observer.update(self)

    def emit(self, event: str, item_name: str) -> None:

        self.last_event = event
        self.last_item_name = item_name
        self.notify()

class NotificationService(Observer):


    def __init__(self):
        self._messages: List[tuple] = []

    def update(self, subject: 'Subject') -> None:
        event = subject.last_event
        name = subject.last_item_name

        if event == 'completed':
            msg = f'Привычка «{name}» отмечена как выполненная.'
            category = 'success'
        elif event == 'undo':
            msg = f'Отмена: «{name}» возвращена в активные.'
            category = 'warning'
        elif event == 'deleted':
            msg = f'Элемент «{name}» удалён.'
            category = 'danger'
        elif event == 'created':
            msg = f'Привычка «{name}» успешно создана.'
            category = 'success'
        elif event == 'preset_loaded':
            msg = f'Пресет «{name}» загружен.'
            category = 'success'
        elif event == 'cloned':
            msg = f'Создана копия: «{name}».'
            category = 'success'
        elif event == 'state_changed':
            msg = f'Статус изменён: {name}'
            category = 'info'
        else:
            msg = f'Событие: {event} — {name}'
            category = 'info'

        print(f"[NotificationService] {msg}")
        self._messages.append((category, msg))

    def pop_messages(self) -> List[tuple]:

        msgs = self._messages.copy()
        self._messages.clear()
        return msgs

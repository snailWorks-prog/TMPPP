from core.patterns.adapter import SQLiteStorageAdapter
from core.patterns.builder import HabitBuilder
from core.patterns.command import MarkTaskCompletedCommand, CommandHistory
from core.patterns.abstract_factory import StudyPresetFactory, HealthPresetFactory, ProductivityPresetFactory
from core.patterns.prototype import PrototypeRegistry
from core.patterns.observer import Subject, NotificationService
from core.patterns.composite import Project
from core.patterns.decorator import RewardDecorator


class TrackerFacade:
    """
    Фасад для трекера. Предоставляет простой интерфейс для контроллеров (например, Flask),
    скрывая логику сложного поэтапного создания объектов и их сохранения в БД.
    """

    def __init__(self):
        self.storage = SQLiteStorageAdapter()
        self.command_history = CommandHistory()
        self.prototype_registry = PrototypeRegistry()
        self.prototype_registry.load_default_prototypes()
        self.subject = Subject()
        self.notification_service = NotificationService()
        self.subject.attach(self.notification_service)

    def create_and_save_habit(self, name: str, schedule: str,
                               goal_days: int, reward: str = '') -> int:
        builder = HabitBuilder()
        habit = (builder
                 .set_name(name)
                 .set_schedule(schedule)
                 .set_goal(goal_days)
                 .set_reminder("09:00")
                 .build())

        # Если указана награда — оборачиваем в RewardDecorator
        if reward and reward.strip():
            habit = RewardDecorator(habit, reward.strip())
            print(f"[Facade] Применён RewardDecorator: '{reward}'")

        saved_id = self.storage.save_item(habit)
        self.subject.emit('created', name)
        return saved_id

    def delete_item(self, item_id: int) -> bool:
        """Удаляет элемент из хранилища по ID. Возвращает True если удалён."""
        item = self.storage.get_item(item_id)
        if not item:
            print(f"[Facade] Элемент ID={item_id} не найден для удаления.")
            return False
        
        name = item.get_name()
        del self.storage._db_items[item_id]
        print(f"[Facade] Элемент ID={item_id} удалён.")
        self.subject.emit('deleted', name)
        return True

    def mark_completed_command(self, item_id: int) -> bool:
        item = self.storage.get_item(item_id)
        if not item:
            return False

        prev_state = getattr(item, 'state_name', 'Todo')

        task_dict = {
            "name": item.get_name(),
            "completed": item.completed,
            "_item": item,
            "prev_state_name": prev_state
        }
        cmd = MarkTaskCompletedCommand(task_dict)
        self.command_history.execute_command(cmd)

        item.completed = task_dict["completed"]
        if hasattr(item, 'state_name'):
            item.state_name = "Done"

        self.subject.emit('completed', item.get_name())
        return True

    def undo_last_command(self) -> bool:
        if not self.command_history._history:
            return False

        cmd = self.command_history._history[-1]
        # Запоминаем prev_state_name ДО pop
        prev_state = cmd._task_dict.get('prev_state_name', 'Todo')
        item = cmd._task_dict.get('_item')

        self.command_history.undo()

        if item is not None:
            # Откатываем completed — команда уже поставила False в task_dict
            item.completed = cmd._task_dict['completed']

            # Откатываем state_name к тому что было ДО команды
            if hasattr(item, 'state_name'):
                item.state_name = prev_state

            self.subject.emit('undo', cmd._task_dict['name'])

        return True

    def get_history_count(self) -> int:
        """Возвращает количество команд в истории (для отображения в UI)."""
        return len(self.command_history._history)

    def load_preset(self, preset_type: str) -> int:
        factories = {
            'study': StudyPresetFactory(),
            'health': HealthPresetFactory(),
            'productivity': ProductivityPresetFactory()
        }
        if preset_type not in factories:
            return 0
        items = factories[preset_type].create_presets()
        for item in items:
            self.storage.save_item(item)
        print(f"[Facade] Пресет '{preset_type}' загружен ({len(items)} элементов)")
        self.subject.emit('preset_loaded', preset_type)
        return len(items)

    def clone_item(self, item_id: int) -> bool:
        item = self.storage.get_item(item_id)
        if not item:
            return False
        cloned = item.clone()
        cloned.name = f"{item.get_name()} (копия)"
        self.storage.save_item(cloned)
        print(f"[Facade] Элемент ID={item_id} клонирован через Prototype")
        self.subject.emit('cloned', cloned.name)
        return True

    def advance_state(self, item_id: int) -> tuple:
        """
        Продвигает элемент по цепочке состояний:
        Todo -> InProgress -> Done.
        Возвращает (True, new_state_name) или (False, None).
        """
        item = self.storage.get_item(item_id)
        if not item or not hasattr(item, 'state_name') or not hasattr(item, 'get_context'):
            return False, None

        ctx = item.get_context()
        old_state = ctx.state.get_name()

        if old_state == "Todo":
            ctx.start_task()
        elif old_state == "InProgress":
            ctx.complete_task()
        else:
            return False, "Done"

        new_state = ctx.state.get_name()
        item.state_name = new_state

        if new_state == "Done":
            item.completed = True
            self.subject.emit('completed', item.get_name())
        else:
            self.subject.emit('state_changed',
                f"{item.get_name()} → {new_state}")

        return True, new_state

    def create_project(self, name: str) -> int:
        project = Project(name)
        saved_id = self.storage.save_project(project)
        print(f"[Facade] Проект '{name}' создан (ID: {saved_id})")
        self.subject.emit('created', f'Проект «{name}»')
        return saved_id

    def add_item_to_project(self, project_id: int, item_id: int) -> bool:
        project = self.storage.get_project(project_id)
        item = self.storage.get_item(item_id)
        if not project or not item:
            return False
        project.add(item)
        print(f"[Facade] Элемент ID={item_id} добавлен в проект ID={project_id}")
        self.subject.emit('state_changed', f'{item.get_name()} → {project.get_name()}')
        return True

    def complete_project(self, project_id: int) -> bool:
        from datetime import date
        project = self.storage.get_project(project_id)
        if not project:
            return False
        project.mark_completed(date.today())
        # Синхронизируем completed и state_name для всех дочерних элементов
        for child in project._children:
            if hasattr(child, 'completed'):
                child.completed = True
            if hasattr(child, 'state_name'):
                child.state_name = "Done"
        self.subject.emit('completed', project.get_name())
        return True
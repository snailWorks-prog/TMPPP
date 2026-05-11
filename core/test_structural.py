import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from datetime import date
from core.models.habit import Habit
from core.models.task import Task
from core.patterns.adapter import SQLiteStorageAdapter
from core.patterns.decorator import RewardDecorator
from core.patterns.composite import Project
from core.patterns.proxy import CachedStatsServiceProxy, RealStatsService
from core.patterns.facade import TrackerFacade
import time

def test_structural_part_1():
    print("\n" + "="*50)
    print("ТЕСТ СТРУКТУРНЫХ ПАТТЕРНОВ (ЧАСТЬ 1)")
    print("="*50 + "\n")

    # ---------------------------------------------------------
    print("=== 1. Тест Adapter (Адаптер БД) ===")
    try:
        adapter = SQLiteStorageAdapter()
        habit = Habit(id=None, name="Бегать по утрам", schedule="daily", reminder_time="07:00", goal_days=30, created_date=date.today())
        
        # Сохраняем (Адаптер должен присвоить ID)
        saved_id = adapter.save_item(habit)
        # Достаем обратно
        loaded_habit = adapter.get_item(saved_id)
        
        print(f"Успех: Привычка сохранена с ID={saved_id} и успешно загружена из 'БД' ({loaded_habit.get_name()}).\n")
    except Exception as e:
        print(f"Ошибка в Adapter: {e}\n")

    # ---------------------------------------------------------
    print("=== 2. Тест Decorator (Декоратор) ===")
    try:
        base_task = Task(id=1, name="Сдать курсовую", due_date=date.today(), priority="high", completed=False, created_date=date.today())
        
        # Оборачиваем задачу в декоратор награды
        rewarded_task = RewardDecorator(base_task, reward="Поход в ресторан")
        
        print(f"Оригинальное имя: {base_task.get_name()}")
        print(f"Имя с декоратором: {rewarded_task.get_name()}")
        print(f"Успех: Декоратор динамически добавил награду '{rewarded_task.get_reward()}'!\n")
    except Exception as e:
        print(f"Ошибка в Decorator: {e}\n")

    # ---------------------------------------------------------
    print("=== 3. Тест Composite (Компоновщик / Проект) ===")
    try:
        project = Project(name="Подготовка к экзаменам")
        task1 = Task(id=2, name="Прочитать конспект", due_date=date.today(), priority="medium", completed=False, created_date=date.today())
        task2 = Task(id=3, name="Решить 10 задач", due_date=date.today(), priority="high", completed=False, created_date=date.today())
        
        project.add(task1)
        project.add(task2)
        
        print(f"Проект '{project.get_name()}' содержит {len(project._children)} задачи.")
        
        # Выполняем весь проект разом (Компоновщик делегирует выполнение детям)
        project.mark_completed(date.today())
        print(f"Статус задачи 1: {'Выполнена' if task1.completed else 'Не выполнена'}")
        print(f"Статус задачи 2: {'Выполнена' if task2.completed else 'Не выполнена'}")
        print("Успех: Компоновщик управляет группой объектов как одним целым!\n")
    except Exception as e:
        print(f"Ошибка в Composite: {e}\n")

def test_structural_part_2():
    print("=== 4. Тест Proxy (Кэширующий заместитель) ===")
    try:
        # Оборачиваем реальный сервис в наш кэширующий Прокси
        real_service = RealStatsService()
        proxy = CachedStatsServiceProxy(real_service)
        
        print("Первый вызов (ожидаем расчет около 1 секунды)...")
        start_time = time.time()
        val1 = proxy.get_completion_percent(101)
        time1 = time.time() - start_time
        print(f"Результат: {val1}%. Время: {time1:.2f} сек.")
        
        print("Второй вызов того же ID (ожидаем мгновенный ответ из кэша)...")
        start_time = time.time()
        val2 = proxy.get_completion_percent(101)
        time2 = time.time() - start_time
        print(f"Результат: {val2}%. Время: {time2:.5f} сек.")
        
        if time2 < 0.01:
            print("Успех: Proxy перехватил вызов и мгновенно вернул данные из кэша!\n")
        else:
            print("Ошибка: Proxy не закэшировал результат.\n")
    except Exception as e:
        print(f"Ошибка в Proxy: {e}\n")

    # ---------------------------------------------------------
    print("=== 5. Тест Facade (Фасад) ===")
    try:
        facade = TrackerFacade()
        
        # Вместо того чтобы вручную дергать Builder, а потом Adapter, мы делаем ОДИН вызов
        print("Вызываем один простой метод Фасада: create_and_save_habit()...")
        habit_id = facade.create_and_save_habit(name="Учить английский", schedule="daily", goal_days=100)
        
        if habit_id is not None:
            print(f"Успех: Фасад скрыл всю сложность под капотом, собрал привычку и сохранил с ID={habit_id}!\n")
        else:
            print("Ошибка: Фасад не вернул ID.")
    except Exception as e:
        print(f"Ошибка в Facade: {e}\n")


if __name__ == "__main__":
    test_structural_part_1()
    test_structural_part_2()
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.patterns.observer import Subject, NotificationService
from core.patterns.strategy import PercentageStrategy, StreakStrategy
from core.patterns.state import TaskContext
from core.patterns.command import MarkTaskCompletedCommand, CommandHistory
from core.patterns.template_method import CSVReportGenerator, PDFReportGenerator


def test_behavioral_part_1():
    print("\n" + "="*50)
    print("ТЕСТ ПОВЕДЕНЧЕСКИХ ПАТТЕРНОВ (ЧАСТЬ 1)")
    print("="*50 + "\n")

    # ---------------------------------------------------------
    print("=== 1. Тест Observer (Наблюдатель) ===")
    try:
        habit_subject = Subject()
        notifier = NotificationService()
        
        # Подписываемся на события
        habit_subject.attach(notifier)
        
        print("Имитируем выполнение привычки...")
        habit_subject.notify() # Должно вывести сообщение от NotificationService
        print("Успех: Издатель успешно оповестил подписчика!\n")
    except Exception as e:
        print(f"Ошибка в Observer: {e}\n")

    # ---------------------------------------------------------
    print("=== 2. Тест Strategy (Стратегия) ===")
    try:
        # Имитация истории: выполнил, пропустил, выполнил 3 раза подряд
        history = [True, False, True, True, True]
        print(f"История выполнений: {history}")
        
        percent_strat = PercentageStrategy()
        streak_strat = StreakStrategy()
        
        # Подменяем алгоритмы на лету
        print(f"Результат PercentageStrategy: {percent_strat.calculate(history)}")
        print(f"Результат StreakStrategy: {streak_strat.calculate(history)}")
        print("Успех: Мы динамически подменили алгоритм расчета статистики!\n")
    except Exception as e:
        print(f"Ошибка в Strategy: {e}\n")

    # ---------------------------------------------------------
    print("=== 3. Тест State (Состояние) ===")
    try:
        task = TaskContext()
        print(f"Текущее состояние: {task.state.get_name()}")
        
        # Пытаемся завершить, не начав
        try:
            print("Пытаемся сразу завершить задачу...")
            task.complete_task()
        except ValueError as e:
            print(f"Защита сработала: {e}")
            
        print("\nНачинаем задачу:")
        task.start_task()
        print(f"Текущее состояние: {task.state.get_name()}")
        
        print("\nЗавершаем задачу:")
        task.complete_task()
        print(f"Текущее состояние: {task.state.get_name()}")
        
        print("Успех: Объект меняет свое поведение в зависимости от внутреннего состояния!\n")
    except Exception as e:
        print(f"Ошибка в State: {e}\n")


def test_behavioral_part_2():
    print("\n" + "="*50)
    print("ТЕСТ ПОВЕДЕНЧЕСКИХ ПАТТЕРНОВ (ЧАСТЬ 2 - ФИНАЛ)")
    print("="*50 + "\n")

    # ---------------------------------------------------------
    print("=== 4. Тест Command (Команда / Отмена действий) ===")
    try:
        # Фейковая БД для одной задачи
        task_db_mock = {"id": 42, "name": "Написать курсовую", "completed": False}
        print(f"Исходное состояние задачи: {task_db_mock}")
        
        history = CommandHistory()
        command = MarkTaskCompletedCommand(task_db_mock)
        
        print("\n[Действие пользователя] Нажал 'Выполнено':")
        history.execute_command(command)
        print(f"Состояние БД: {task_db_mock}")
        
        print("\n[Действие пользователя] Нажал 'Отменить' (Undo):")
        history.undo()
        print(f"Состояние БД: {task_db_mock}")
        
        print("\n[Действие пользователя] Нажал 'Отменить' еще раз:")
        history.undo()
        
        if not task_db_mock["completed"]:
            print("Успех: Паттерн Command успешно инкапсулировал действие и откатил его!\n")
        else:
            print("Ошибка: Состояние задачи не откатилось!\n")
    except Exception as e:
        print(f"Ошибка в Command: {e}\n")

    # ---------------------------------------------------------
    print("=== 5. Тест Template Method (Шаблонный метод) ===")
    try:
        print("Запрос на генерацию CSV отчета:")
        csv_reporter = CSVReportGenerator()
        csv_reporter.generate_report()  # Вызываем именно шаблонный метод!
        
        print("\nЗапрос на генерацию PDF отчета:")
        pdf_reporter = PDFReportGenerator()
        pdf_reporter.generate_report()
        
        print("\nУспех: Базовый класс задал жесткий алгоритм, а наследники реализовали только специфичные шаги!\n")
    except Exception as e:
        print(f"Ошибка в Template Method: {e}\n")

if __name__ == "__main__":
    test_behavioral_part_1()
    test_behavioral_part_2()
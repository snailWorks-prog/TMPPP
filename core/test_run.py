import sys
import os
# Оставляем твой фикс для путей, чтобы импорты работали откуда угодно
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from datetime import date

# Импорты моделей и всех 5 порождающих паттернов
from core.models.habit import Habit
from core.patterns.factory import ItemFactory
from core.patterns.abstract_factory import StudyPresetFactory
from core.patterns.singleton import AppContext
from core.patterns.builder import HabitBuilder
from core.patterns.prototype import PrototypeRegistry

def test_all_creational_patterns():
    print("\n" + "="*50)
    print("ИНТЕГРАЦИОННЫЙ ТЕСТ: 5 ПОРОЖДАЮЩИХ ПАТТЕРНОВ")
    print("="*50 + "\n")

    # ---------------------------------------------------------
    print("=== 1. Тест Factory Method ===")
    try:
        habit = ItemFactory.create_item(
            'habit', 
            id=1, 
            name="Делать зарядку", 
            schedule="daily", 
            reminder_time="08:00", 
            goal_days=30, 
            created_date=date.today()
        )
        print(f"Успех: Фабрика создала объект '{habit.get_name()}' типа '{habit.get_type()}'\n")
    except Exception as e:
        print(f"Ошибка в Factory Method: {e}\n")

    # ---------------------------------------------------------
    print("=== 2. Тест Abstract Factory ===")
    try:
        study_factory = StudyPresetFactory()
        presets = study_factory.create_presets()
        print(f"Успех: Создан пресет из {len(presets)} элементов:")
        for item in presets:
            print(f"  -> [{item.get_type().upper()}] {item.get_name()}")
        print()
    except Exception as e:
        print(f"Ошибка в Abstract Factory: {e}\n")

    # ---------------------------------------------------------
    print("=== 3. Тест Singleton ===")
    try:
        context1 = AppContext()
        context2 = AppContext()
        print(f"Адрес context1: {id(context1)}")
        print(f"Адрес context2: {id(context2)}")
        if id(context1) == id(context2):
            print("Успех: Singleton работает, объекты идентичны!\n")
        else:
            print("Ошибка: Созданы разные объекты!\n")
    except Exception as e:
        print(f"Ошибка в Singleton: {e}\n")

    # ---------------------------------------------------------
    print("=== 4. Тест Builder ===")
    try:
        builder = HabitBuilder()
        built_habit = (builder
                 .set_name("Медитация")
                 .set_schedule("daily")
                 .set_reminder("07:00")
                 .set_goal(30)
                 .build())
        print(f"Успех: Билдер собрал привычку '{built_habit.get_name()}' с целью {built_habit.goal_days} дней.\n")
    except Exception as e:
        print(f"Ошибка в Builder: {e}\n")

    # ---------------------------------------------------------
    print("=== 5. Тест Prototype (Registry) ===")
    try:
        registry = PrototypeRegistry()
        template_habit = Habit(id=999, name="Пить 2л воды", schedule="daily", reminder_time="10:00", goal_days=21, created_date=date.today())
        
        registry.add_prototype("water_routine", template_habit)
        cloned_habit = registry.get_prototype("water_routine")
        
        print(f"Оригинал ID={template_habit.get_id()} | Клон ID={cloned_habit.get_id()}")
        if id(template_habit) != id(cloned_habit) and cloned_habit.get_id() is None:
            print("Успех: Реестр вернул чистый клон! Паттерн Prototype работает идеально.\n")
        else:
            print("Ошибка: Реестр вернул тот же объект или не сбросил ID.\n")
    except Exception as e:
        print(f"Ошибка в Prototype Registry: {e}\n")

    print("="*50)
    print("ВСЕ ТЕСТЫ ПОРОЖДАЮЩИХ ПАТТЕРНОВ ЗАВЕРШЕНЫ!")
    print("="*50 + "\n")

if __name__ == "__main__":
    test_all_creational_patterns()
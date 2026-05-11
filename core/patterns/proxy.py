from abc import ABC, abstractmethod
import time
import random


class IStatsService(ABC):

    @abstractmethod
    def get_completion_percent(self, item_id: int) -> float:

        pass


class RealStatsService(IStatsService):

    
    def get_completion_percent(self, item_id: int) -> float:

        print(f"[RealStatsService] Выполняю тяжелый расчет статистики для ID: {item_id}...")
        time.sleep(1)  # Имитация долгого запроса или вычислений
        # Фиктивное значение: случайный процент (или можно вернуть 75.5)
        return round(random.uniform(10.0, 100.0), 2)


class CachedStatsServiceProxy(IStatsService):

    
    def __init__(self, real_service: IStatsService = None):
        self._real_service = real_service or RealStatsService()
        self._cache: dict[int, float] = {}
        
    def get_completion_percent(self, item_id: int) -> float:
        if item_id in self._cache:
            print(f"[Proxy] Возвращаю закэшированное значение для ID: {item_id}")
            return self._cache[item_id]
            
        print(f"[Proxy] Значение для ID: {item_id} не найдено. Обращаюсь к реальному сервису...")
        result = self._real_service.get_completion_percent(item_id)
        self._cache[item_id] = result
        print(f"[Proxy] Результат для ID: {item_id} успешно закэширован.")
        return result

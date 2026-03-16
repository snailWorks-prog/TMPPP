import threading
from typing import Optional, Any, Dict

class AppContext:
    _instance: Optional['AppContext'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> 'AppContext':
        if cls._instance is None:
            with cls._lock:
                # Double-checked locking
                if cls._instance is None:
                    cls._instance = super(AppContext, cls).__new__(cls)
                    # Initialize configuration dictionary, DB connection, etc. here
        return cls._instance

    def get_storage(self) -> Any:
        # Здесь будет храниться подключение к БД
        return None

    def get_config(self) -> Dict[str, Any]:
        # Здесь будет храниться конфигурация приложения
        return {}

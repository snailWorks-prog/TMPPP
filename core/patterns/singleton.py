import threading
from typing import Optional, Any, Dict

class AppContext:
    _instance: Optional['AppContext'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> 'AppContext':
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(AppContext, cls).__new__(cls)
        return cls._instance

    def get_storage(self) -> Any:
        return None

    def get_config(self) -> Dict[str, Any]:
        return {}

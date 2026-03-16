from dataclasses import dataclass
from datetime import date

@dataclass
class Log:

    id: int
    item_id: int
    date: date
    completed: bool

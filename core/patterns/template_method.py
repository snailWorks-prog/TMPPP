import io
import csv
from abc import ABC, abstractmethod
from typing import List

class ReportGenerator(ABC):


    def __init__(self):
        self._raw_data: List[dict] = []
        self._output: str = ""

    def generate_report(self, items: list) -> str:
        self.gather_data(items)
        self.format_data()
        return self.save_report()

    def gather_data(self, items: list) -> None:
        self._raw_data = [
            {
                "id": item.get_id(),
                "name": item.get_name(),
                "type": item.get_type(),
                "completed": getattr(item, 'completed', False),
                "schedule": getattr(item, 'schedule', '-'),
                "goal_days": getattr(item, 'goal_days', '-'),
            }
            for item in items
        ]

    @abstractmethod
    def format_data(self) -> None:

        pass

    @abstractmethod
    def save_report(self) -> str:
        pass


class CSVReportGenerator(ReportGenerator):


    def format_data(self) -> None:
        output = io.StringIO()
        writer = csv.DictWriter(
            output,
            fieldnames=["id", "name", "type", "completed", "schedule", "goal_days"]
        )
        writer.writeheader()
        writer.writerows(self._raw_data)
        self._output = output.getvalue()

    def save_report(self) -> str:
        return self._output


class PDFReportGenerator(ReportGenerator):


    def format_data(self) -> None:
        lines = []
        lines.append("HABIT & TASK TRACKER — ОТЧЁТ О ПРОГРЕССЕ")
        lines.append("=" * 50)
        lines.append("")
        for row in self._raw_data:
            status = "✓ Выполнено" if row["completed"] else "○ Активна"
            lines.append(f"[{row['type'].upper()}] {row['name']}")
            lines.append(f"  ID: {row['id']}  |  Статус: {status}")
            if row["schedule"] != "-":
                lines.append(f"  Расписание: {row['schedule']}  |  Цель: {row['goal_days']} дн.")
            lines.append("")
        lines.append("=" * 50)
        lines.append(f"Всего элементов: {len(self._raw_data)}")
        done = sum(1 for r in self._raw_data if r["completed"])
        lines.append(f"Выполнено: {done} / {len(self._raw_data)}")
        self._output = "\n".join(lines)

    def save_report(self) -> str:
        return self._output

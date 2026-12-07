# Планер: работа со списком задач
from datetime import date


class Task:
    def __init__(self, title, deadline, priority=2):
        if not title.strip():
            raise ValueError("Название задачи не может быть пустым")
        if priority not in (1, 2, 3):
            raise ValueError("Приоритет должен быть 1, 2 или 3")
        self.title = title.strip()
        self.deadline = deadline
        self.priority = priority  # 1 - высокий, 3 - низкий
        self.done = False

    def mark_done(self):
        self.done = True

    def is_overdue(self, today):
        return not self.done and self.deadline < today


def overdue_tasks(tasks, today):
    return [t for t in tasks if t.is_overdue(today)]


def sort_tasks(tasks):
    # сначала по сроку, при одинаковом сроке по приоритету
    return sorted(tasks, key=lambda t: (t.deadline, t.priority))


if __name__ == "__main__":
    tasks = [
        Task("Изучить аналоги", date(2026, 10, 30), 1),
        Task("Нарисовать макет", date(2026, 11, 6)),
    ]
    for t in sort_tasks(tasks):
        print(t.title, t.deadline, "просрочена" if t.is_overdue(date.today()) else "")

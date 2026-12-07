from datetime import date

import pytest

from planner import Task, overdue_tasks, sort_tasks

TODAY = date(2026, 12, 7)


def test_empty_title():
    with pytest.raises(ValueError):
        Task("   ", TODAY)


@pytest.mark.parametrize("priority", [0, 4])
def test_wrong_priority(priority):
    with pytest.raises(ValueError):
        Task("Задача", TODAY, priority)


def test_overdue():
    assert Task("Вчера", date(2026, 12, 6)).is_overdue(TODAY)


def test_deadline_today_not_overdue():
    assert not Task("Сегодня", TODAY).is_overdue(TODAY)


def test_done_task_not_overdue():
    t = Task("Вчера", date(2026, 12, 6))
    t.mark_done()
    assert not t.is_overdue(TODAY)


def test_overdue_list():
    a = Task("A", date(2026, 12, 1))
    b = Task("B", date(2026, 12, 10))
    assert overdue_tasks([a, b], TODAY) == [a]


def test_sort_by_deadline_then_priority():
    a = Task("A", date(2026, 12, 10), 3)
    b = Task("B", date(2026, 12, 10), 1)
    c = Task("C", date(2026, 12, 8), 2)
    assert [t.title for t in sort_tasks([a, b, c])] == ["C", "B", "A"]

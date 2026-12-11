import pytest

from project import (
    add_expense,
    load_expenses,
    parse_amount,
    save_expenses,
    total_expenses,
    totals_by_category,
)


def test_parse_amount():
    assert parse_amount("25.5") == 25.5
    assert parse_amount(" 10 ") == 10.0
    with pytest.raises(ValueError):
        parse_amount("abc")
    with pytest.raises(ValueError):
        parse_amount("-5")
    with pytest.raises(ValueError):
        parse_amount("0")


def test_add_expense():
    expenses = []
    e = add_expense(expenses, 50, " Food ", " lunch ", when="2026-12-11")
    assert len(expenses) == 1
    assert e == {
        "amount": 50.0,
        "category": "food",
        "description": "lunch",
        "date": "2026-12-11",
    }
    with pytest.raises(ValueError):
        add_expense(expenses, -1, "food", "bad")


def test_total_expenses():
    expenses = []
    assert total_expenses(expenses) == 0
    add_expense(expenses, 10, "food", "a")
    add_expense(expenses, 15.5, "transport", "b")
    assert total_expenses(expenses) == 25.5


def test_totals_by_category():
    expenses = []
    add_expense(expenses, 10, "food", "a")
    add_expense(expenses, 5, "food", "b")
    add_expense(expenses, 20, "transport", "c")
    assert totals_by_category(expenses) == {"food": 15, "transport": 20}
    assert totals_by_category([]) == {}


def test_save_and_load_expenses(tmp_path):
    path = tmp_path / "data.json"
    expenses = []
    add_expense(expenses, 12, "food", "عشاء", when="2026-12-11")
    save_expenses(str(path), expenses)
    assert load_expenses(str(path)) == expenses
    assert load_expenses(str(tmp_path / "missing.json")) == []

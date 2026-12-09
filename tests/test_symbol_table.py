import pytest
from src.symbol_table import SymbolTable


def test_insert():
    table = SymbolTable()
    table.insert("age", "int", 20)

    assert table.lookup("age") == {
        "type": "int",
        "value": 20
    }


def test_duplicate_declaration():
    table = SymbolTable()
    table.insert("age", "int", 20)

    with pytest.raises(ValueError):
        table.insert("age", "int", 25)


def test_update():
    table = SymbolTable()
    table.insert("age", "int", 20)
    table.update("age", 25)

    assert table.lookup("age")["value"] == 25


def test_delete():
    table = SymbolTable()
    table.insert("age", "int", 20)
    table.delete("age")

    with pytest.raises(NameError):
        table.lookup("age")


def test_undeclared_identifier():
    table = SymbolTable()

    with pytest.raises(NameError):
        table.lookup("salary")
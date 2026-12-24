from unittest.mock import mock_open, patch

import pytest

from src.utils import read_file


@pytest.mark.parametrize(
    "file_name, mock_data, expected_data",
    [
        (
            "any_path.json",
            '[{"name": "Телевизоры", "description": "Современные телевизоры"}]',
            [{"name": "Телевизоры", "description": "Современные телевизоры"}],
        ),
    ],
)
def test_read_file(file_name: str, mock_data: str, expected_data: list[dict]) -> None:
    """Тест чтения файла"""
    with patch("builtins.open", mock_open(read_data=mock_data)):
        assert read_file(file_name) == expected_data


@pytest.mark.parametrize(
    "file_name, invalid_content",
    [
        ("any_path.json", ""),  # Пустой файл
        ("any_path.csv", ""),  # Файл другого формата
        ("any_path.json", "[]"),  # Пустой список
        ("any_path.json", "не json текст"),  # Битый JSON
        ("any_path.json", '{"a": 1}') #Не список, а словарь
    ],
)
def test_read_file_empty_list(file_name: str, invalid_content: str) -> None:
    """Тест возврата пустого списка"""
    with patch("builtins.open", mock_open(read_data=invalid_content)):
        assert read_file(file_name) == []


def test_read_file_not_found() -> None:
    """Тест случая ненайденного файла"""
    with patch("builtins.open", side_effect=FileNotFoundError):
        assert read_file("non_existent.json") == []

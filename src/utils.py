import json
import logging
from json import JSONDecodeError
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
logger = logging.getLogger(__name__)
file_handler = logging.FileHandler(BASE_DIR / "logs" / "utils.log", "w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s %(name)s %(levelname)s: %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.INFO)


def read_file(file_path: str | Path) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            logger.info("Файл успешно прочитан")
            if isinstance(data, list):
                return data
            else:
                logger.error("JSON-файл содержит данные в неверном представлении")
                return []
    except FileNotFoundError:
        logger.error("Файл не обнаружен, возвращен пустой список")
        return []
    except (UnicodeDecodeError, JSONDecodeError) as ex:
        logger.warning(f"Произошла ошибка {ex}, возвращен пустой список")
        return []

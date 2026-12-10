import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "rental_data.json"


def load_data():
    DATA_DIR.mkdir(exist_ok=True)

    if not DATA_FILE.exists():
        return {
            "properties": [],
            "tenants": [],
            "payments": []
        }

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid data format.")

        for key in ("properties", "tenants", "payments"):
            if not isinstance(data.get(key), list):
                raise ValueError(f"Invalid {key} data.")

        return data

    except (json.JSONDecodeError, ValueError) as error:
        raise RuntimeError(f"Unable to load rental data: {error}")


def save_data(data):
    DATA_DIR.mkdir(exist_ok=True)

    temporary_file = DATA_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    temporary_file.replace(DATA_FILE)

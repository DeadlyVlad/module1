# main.py
# Варіант 19
# Відомі дві швидкості, одна в кілометрах на годину, друга в метрах за секунду.
# Яка з них більша?

import json
from pathlib import Path

from functions import (
    compare_speeds,
    format_number,
    kmh_to_ms,
    ms_to_kmh,
    normalize_lang,
    tr,
)

DATA_FILE = Path(__file__).with_name("MyData.json")


def is_correct_speed(value):
    """Перевіряє, чи є значення швидкості коректним числом."""
    return isinstance(value, (int, float)) and value >= 0


def read_data():
    """Читає дані з MyData.json. Якщо дані некоректні — повертає None."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        v1 = data.get("v1")
        v2 = data.get("v2")
        lang = data.get("lang", "uk")

        if not is_correct_speed(v1) or not is_correct_speed(v2):
            return None

        return {"v1": v1, "v2": v2, "lang": normalize_lang(lang)}
    except (FileNotFoundError, json.JSONDecodeError, OSError, TypeError):
        return None


def input_speed(prompt_text):
    """Вводить швидкість з перевіркою коректності."""
    while True:
        try:
            value = float(input(prompt_text).replace(",", "."))
            if value >= 0:
                return int(value) if value.is_integer() else value
        except ValueError:
            pass
        print("Некоректне значення! Введіть число більше або рівне 0.")


def save_data():
    """Запитує дані у користувача та зберігає їх у файл MyData.json."""
    v1 = input_speed(tr("input_v1", "uk"))
    v2 = input_speed(tr("input_v2", "uk"))
    lang = input(tr("input_lang", "uk")).strip().lower()

    data = {"v1": v1, "v2": v2, "lang": lang}
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print(tr("saved", "uk", filename=DATA_FILE.name))


def show_result(data):
    """Виводить результат роботи програми."""
    v1 = data["v1"]
    v2 = data["v2"]
    lang = normalize_lang(data["lang"])

    v1_text = format_number(v1, lang)
    v2_text = format_number(v2, lang)
    v1_ms_text = format_number(kmh_to_ms(v1), lang)
    v2_kmh_text = format_number(ms_to_kmh(v2), lang)

    print(tr("language_line", lang))
    print(tr("v1_line", lang, v1=v1_text))
    print(tr("v2_line", lang, v2=v2_text))
    print()
    print(tr("convert_v1", lang, v1=v1_text, v1_ms=v1_ms_text))
    print(tr("convert_v2", lang, v2=v2_text, v2_kmh=v2_kmh_text))

    result_key = compare_speeds(v1, v2)
    print(tr(result_key, lang, v1=v1_text, v2=v2_text))


def main():
    data = read_data()

    if data is None:
        save_data()
        return

    show_result(data)


if __name__ == "__main__":
    main()

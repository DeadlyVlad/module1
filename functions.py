# functions.py
# Модуль з власними функціями для модульного контролю

TRANSLATIONS = {
    "uk": {
        "language_line": "Мова: Українська",
        "v1_line": "Швидкість v1 (км/год): {v1}",
        "v2_line": "Швидкість v2 (м/с): {v2}",
        "convert_v1": "Швидкість {v1} км/год = {v1_ms} м/с",
        "convert_v2": "Швидкість {v2} м/с = {v2_kmh} км/год",
        "less": "Швидкість v1={v1} км/год менша ніж швидкість v2={v2}м/с",
        "greater": "Швидкість v1={v1} км/год більша ніж швидкість v2={v2}м/с",
        "equal": "Швидкість v1={v1} км/год дорівнює швидкості v2={v2}м/с",
        "input_v1": "Введіть швидкість v1 (км/год): ",
        "input_v2": "Введіть швидкість v2 (м/с): ",
        "input_lang": "Введіть мову інтерфейсу: ",
        "saved": "Дані збережено в файл {filename}",
        "bad_number": "Некоректне значення! Введіть число більше або рівне 0."
    },
    "en": {
        "language_line": "Language: English",
        "v1_line": "Speed v1 (km/h): {v1}",
        "v2_line": "Speed v2 (m/s): {v2}",
        "convert_v1": "Speed {v1} km/h = {v1_ms} m/s",
        "convert_v2": "Speed {v2} m/s = {v2_kmh} km/h",
        "less": "Speed v1={v1} km/h is less than speed v2={v2}m/s",
        "greater": "Speed v1={v1} km/h is greater than speed v2={v2}m/s",
        "equal": "Speed v1={v1} km/h equals speed v2={v2}m/s",
        "input_v1": "Enter speed v1 (km/h): ",
        "input_v2": "Enter speed v2 (m/s): ",
        "input_lang": "Enter interface language: ",
        "saved": "Data saved to file {filename}",
        "bad_number": "Incorrect value! Enter a number greater than or equal to 0."
    }
}


def normalize_lang(lang):
    """Повертає коректний код мови. Якщо мова некоректна — українська."""
    lang = str(lang).strip().lower()
    return lang if lang in TRANSLATIONS else "uk"


def tr(key, lang="uk", **kwargs):
    """Функція перекладу тексту інтерфейсу."""
    lang = normalize_lang(lang)
    text = TRANSLATIONS[lang].get(key, key)
    return text.format(**kwargs)


def kmh_to_ms(speed_kmh):
    """Переведення км/год у м/с."""
    return speed_kmh / 3.6


def ms_to_kmh(speed_ms):
    """Переведення м/с у км/год."""
    return speed_ms * 3.6


def compare_speeds(v1_kmh, v2_ms):
    """
    Порівнює швидкості.
    v1_kmh — швидкість у км/год, v2_ms — швидкість у м/с.
    """
    v1_ms = kmh_to_ms(v1_kmh)
    if abs(v1_ms - v2_ms) < 0.000001:
        return "equal"
    if v1_ms > v2_ms:
        return "greater"
    return "less"


def format_number(value, lang="uk"):
    """Форматує число: без зайвих нулів, для української — кома як десятковий знак."""
    if abs(value - round(value)) < 0.000001:
        result = str(int(round(value)))
    else:
        result = f"{value:.1f}".rstrip("0").rstrip(".")

    if normalize_lang(lang) == "uk":
        result = result.replace(".", ",")
    return result

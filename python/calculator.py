# Первый алгоритм: Расчёт примерной стоимости заказа

BASE_PRICES = {
    "cake": 900,
    "cupcake": 130,
    "cookie": 45
}

MIN_ORDER = {
    "cake": 1,
    "cupcake": 6,
    "cookie": 10
}

FLAVOR_MULTIPLIERS = {
    "classic": 1.0,
    "rich": 1.2,
    "premium": 1.45
}

FIXED_EXTRAS = {
    "inscription": 500,
    "berries": 700,
    "pack": 400
}

PERCENT_EXTRAS = {
    "decor": 15,
    "urgent": 20
}


def format_rub(value: float) -> str:
    return f"{round(value):,}".replace(",", " ") + " ₽"


def calculate_order(
    category: str,
    quantity: float,
    flavor: str = "classic",
    decor: bool = False,
    urgent: bool = False,
    inscription: bool = False,
    berries: bool = False,
    pack: bool = False
):
    """
    Возвращает словарь с итоговой суммой и расшифровкой.
    При ошибке выводит сообщение через print и возвращает None.
    """

    # Проверка категории
    if category not in BASE_PRICES:
        print(f"Ошибка: неизвестная категория '{category}'. "
              f"Допустимые: {', '.join(BASE_PRICES.keys())}")
        return None

    # Проверка количества
    if quantity is None or quantity <= 0:
        print("Ошибка: количество должно быть положительным числом.")
        return None

    # Проверка минимального объёма
    if quantity < MIN_ORDER[category]:
        print(f"Ошибка: минимальный заказ для категории '{category}' — "
              f"{MIN_ORDER[category]}.")
        return None

    # Проверка вкуса
    if flavor not in FLAVOR_MULTIPLIERS:
        print(f"Ошибка: неизвестный вкус '{flavor}'. "
              f"Допустимые: {', '.join(FLAVOR_MULTIPLIERS.keys())}")
        return None

    qty = quantity
    base = qty * BASE_PRICES[category]
    mult = FLAVOR_MULTIPLIERS[flavor]
    base_with_flavor = base * mult

    breakdown = [
        ("Основа", f"{qty} × {format_rub(BASE_PRICES[category])}")
    ]

    if mult > 1.0:
        breakdown.append(
            ("Насыщенность вкуса", "+" + format_rub(base_with_flavor - base))
        )

    extra = 0.0

    if decor:
        sum_ = base_with_flavor * PERCENT_EXTRAS["decor"] / 100
        extra += sum_
        breakdown.append(("Сложный декор", "+" + format_rub(sum_)))

    if urgent:
        sum_ = base_with_flavor * PERCENT_EXTRAS["urgent"] / 100
        extra += sum_
        breakdown.append(("Срочный заказ", "+" + format_rub(sum_)))

    if inscription:
        extra += FIXED_EXTRAS["inscription"]
        breakdown.append(("Надпись на заказ",
                          "+" + format_rub(FIXED_EXTRAS["inscription"])))

    if berries:
        extra += FIXED_EXTRAS["berries"]
        breakdown.append(("Свежие ягоды",
                          "+" + format_rub(FIXED_EXTRAS["berries"])))

    if pack:
        extra += FIXED_EXTRAS["pack"]
        breakdown.append(("Подарочная упаковка",
                          "+" + format_rub(FIXED_EXTRAS["pack"])))

    total = base_with_flavor + extra

    return {
        "category": category,
        "quantity": qty,
        "total": round(total),
        "total_formatted": format_rub(total),
        "breakdown": breakdown
    }

# Второй алгоритм: Валидация заявки

import re

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validate_order(data: dict) -> bool:
    """
    Проверяет заявку из формы «Оформить заказ».
    При ошибке выводит сообщение через print и возвращает False.
    При успехе возвращает True.
    """

    # Проверка, что data — словарь
    if not isinstance(data, dict):
        print("Ошибка: данные заявки должны быть словарём.")
        return False

    category = (data.get("category") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    description = (data.get("description") or "").strip()

    # 1. Заполненность всех полей
    missing = []
    if not category:
        missing.append("категория")
    if not email:
        missing.append("email")
    if not phone:
        missing.append("телефон")
    if not description:
        missing.append("описание")

    if missing:
        print(f"Ошибка: заполните поля — {', '.join(missing)}.")
        return False

    # 2. Корректность email
    if not EMAIL_RE.match(email):
        print(f"Ошибка: некорректный email '{email}'.")
        return False

    # 3. Телефон: минимум 10 цифр
    digits = re.sub(r"\D", "", phone)
    if len(digits) < 10:
        print(f"Ошибка: некорректный телефон '{phone}' — "
              f"нужно минимум 10 цифр, получено {len(digits)}.")
        return False

    print("Заявка прошла валидацию.")
    return True


# Третий алгоритм: Просмотр работ и вкусов по категории

CATALOG = {
    "cakes": {
        "title": "Торты на заказ",
        "works": [
            "images/cake1.jpg",
            "images/cake2.jpg",
            "images/cake3.jpg",
            "images/cake4.jpg"
        ],
        "flavors": {
            "Коржи": [
                "Ванильный бисквит", "Шоколадный бисквит",
                "Красный бархат", "Морковный", "Кокосовый",
                "Медовый", "Ореховый", "Кофейный"
            ],
            "Начинки и кремы": [
                "Крем-чиз", "Шоколадный ганаш", "Карамель с солью",
                "Ягодный конфи", "Лимонный курд", "Ореховая паста"
            ],
            "Декор": [
                "Живые цветы", "Ягоды и фрукты",
                "Шоколадные фигурки", "Надпись на заказ",
                "Мастичные фигурки", "Минимализм"
            ]
        }
    },
    "cupcakes": {
        "title": "Капкейки",
        "works": [
            "images/cupcake1.jpg",
            "images/cupcake2.jpg"
        ],
        "flavors": {
            "Основа": [
                "Ванильная", "Шоколадная", "Красный бархат",
                "Морковная", "Лимонная", "Кокосовая", "Кофейная"
            ],
            "Крем": [
                "Крем-чиз", "Сливочный", "Шоколадный ганаш",
                "Карамельный", "Ягодный", "Фисташковый"
            ]
        }
    },
    "cookies": {
        "title": "Печенье ручной работы",
        "works": [
            "images/cookie1.jpg",
            "images/cookie2.jpg"
        ],
        "flavors": {
            "Виды": [
                "Овсяное", "Песочное", "Шоколадное",
                "Имбирное", "Миндальное", "Кокосовое", "Лимонное"
            ],
            "Добавки": [
                "Шоколадные капли", "Белый шоколад", "Орехи",
                "Изюм", "Клюква", "Цукаты", "Кунжут"
            ]
        }
    }
}


def render_category(key: str):

    if not key or not isinstance(key, str):
        print("Ошибка: ключ категории должен быть непустой строкой.")
        return None

    cat = CATALOG.get(key)
    if not cat:
        print(f"Ошибка: категория '{key}' не найдена. "
              f"Допустимые: {', '.join(CATALOG.keys())}")
        return None

    if not cat.get("works"):
        print(f"Ошибка: для категории '{key}' не заданы работы.")
        return None

    if not cat.get("flavors"):
        print(f"Ошибка: для категории '{key}' не заданы вкусы.")
        return None

    return {
        "title": cat["title"],
        "works": list(cat["works"]),
        "flavors": {group: list(items)
                    for group, items in cat["flavors"].items()}
    }

# Пример использования
if __name__ == "__main__":
    print("=== Тест 1: корректный расчёт ===")
    order = calculate_order("cake", 2, flavor="rich", decor=True)
    if order:
        print("Итог:", order["total_formatted"])

    print("\n=== Тест 2: неизвестная категория ===")
    calculate_order("pie", 1)

    print("\n=== Тест 3: слишком маленький вес ===")
    calculate_order("cake", 0.5)

    print("\n=== Тест 4: неизвестный вкус ===")
    calculate_order("cupcake", 12, flavor="mega")

    print("\n=== Тест 5: валидная заявка ===")
    validate_order({
        "category": "Торт",
        "email": "client@example.com",
        "phone": "+7 (999) 123-45-67",
        "description": "Шоколадный торт на 10 человек"
    })

    print("\n=== Тест 6: пустые поля ===")
    validate_order({"category": "", "email": "", "phone": "", "description": ""})

    print("\n=== Тест 7: некорректный email ===")
    validate_order({
        "category": "Торт",
        "email": "client@",
        "phone": "+7 (999) 123-45-67",
        "description": "Торт"
    })

    print("\n=== Тест 8: короткий телефон ===")
    validate_order({
        "category": "Торт",
        "email": "client@example.com",
        "phone": "12345",
        "description": "Торт"
    })

    print("\n=== Тест 9: корректная категория ===")
    page = render_category("cakes")
    if page:
        print("Категория:", page["title"])

    print("\n=== Тест 10: несуществующая категория ===")
    render_category("pies")
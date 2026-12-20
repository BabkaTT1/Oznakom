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
) -> dict:
    """
    Возвращает словарь с итоговой суммой и расшифровкой.

    category  — 'cake' | 'cupcake' | 'cookie'
    quantity  — вес в кг (для торта) или количество штук
    flavor    — 'classic' | 'rich' | 'premium'
    """
    if category not in BASE_PRICES:
        raise ValueError(f"Неизвестная категория: {category}")

    qty = max(MIN_ORDER[category], quantity)
    base = qty * BASE_PRICES[category]

    mult = FLAVOR_MULTIPLIERS.get(flavor, 1.0)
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


import re

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validate_order(data: dict) -> dict:
    category = (data.get("category") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    description = (data.get("description") or "").strip()

    if not category or not email or not phone or not description:
        return {"ok": False, "message": "Пожалуйста, заполните все поля."}
    if not EMAIL_RE.match(email):
        return {"ok": False, "message": "Проверьте адрес электронной почты."}

    digits = re.sub(r"\D", "", phone)
    if len(digits) < 10:
        return {"ok": False, "message": "Проверьте номер телефона."}

    return {"ok": True, "message": ""}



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

def render_category(key: str) -> dict:
    cat = CATALOG.get(key)
    if not cat:
        return {}

    return {
        "title": cat["title"],
        "works": list(cat["works"]),
        "flavors": {group: list(items)
                    for group, items in cat["flavors"].items()}
    }


# Пример использования
if __name__ == "__main__":
    order = calculate_order(
        category="cake",
        quantity=2,
        flavor="rich",
        decor=True
    )
    print("Расчёт:", order["total_formatted"])
    for name, value in order["breakdown"]:
        print(f"  {name}: {value}")
    request = {
        "category": "Торт",
        "email": "client@example.com",
        "phone": "+7 (999) 123-45-67",
        "description": "Шоколадный торт на 10 человек"
    }
    print("Валидация:", validate_order(request))
    page = render_category("cakes")
    print("Категория:", page["title"])
    print("Работ:", len(page["works"]))
    print("Групп вкусов:", list(page["flavors"].keys()))
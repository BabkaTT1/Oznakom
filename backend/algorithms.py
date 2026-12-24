import re

BASE_PRICES = {"cake": 900, "cupcake": 130, "cookie": 45}
MIN_ORDER = {"cake": 1, "cupcake": 6, "cookie": 10}
FLAVOR_MULTIPLIERS = {"classic": 1.0, "rich": 1.2, "premium": 1.45}
FIXED_EXTRAS = {"inscription": 500, "berries": 700, "pack": 400}
PERCENT_EXTRAS = {"decor": 15, "urgent": 20}

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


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
    pack: bool = False,
) -> dict:
    if category not in BASE_PRICES:
        raise ValueError(f"Неизвестная категория: {category}")

    qty = max(MIN_ORDER[category], float(quantity))
    base = qty * BASE_PRICES[category]
    mult = FLAVOR_MULTIPLIERS.get(flavor, 1.0)
    base_with_flavor = base * mult

    breakdown = [("Основа", f"{qty} × {format_rub(BASE_PRICES[category])}")]
    if mult > 1.0:
        breakdown.append(
            ("Насыщенность вкуса", "+" + format_rub(base_with_flavor - base))
        )

    extra = 0.0
    if decor:
        s = base_with_flavor * PERCENT_EXTRAS["decor"] / 100
        extra += s
        breakdown.append(("Сложный декор", "+" + format_rub(s)))
    if urgent:
        s = base_with_flavor * PERCENT_EXTRAS["urgent"] / 100
        extra += s
        breakdown.append(("Срочный заказ", "+" + format_rub(s)))

    for flag, key, label in [
        (inscription, "inscription", "Надпись на заказ"),
        (berries, "berries", "Свежие ягоды"),
        (pack, "pack", "Подарочная упаковка"),
    ]:
        if flag:
            extra += FIXED_EXTRAS[key]
            breakdown.append((label, "+" + format_rub(FIXED_EXTRAS[key])))

    total = base_with_flavor + extra
    return {
        "category": category,
        "quantity": qty,
        "total": round(total),
        "total_formatted": format_rub(total),
        "breakdown": [{"name": n, "value": v} for n, v in breakdown],
    }


def validate_order(data: dict) -> dict:
    category = (data.get("category") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    description = (data.get("description") or "").strip()

    if not category or not email or not phone or not description:
        return {"ok": False, "message": "Пожалуйста, заполните все поля."}
    if not EMAIL_RE.match(email):
        return {"ok": False, "message": "Проверьте адрес электронной почты."}
    if len(re.sub(r"\D", "", phone)) < 10:
        return {"ok": False, "message": "Проверьте номер телефона."}
    return {"ok": True, "message": ""}
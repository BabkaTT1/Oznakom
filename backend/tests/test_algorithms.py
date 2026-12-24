import pytest
from algorithms import calculate_order, validate_order
from catalog import render_category


def test_calculate_cake_basic():
    r = calculate_order("cake", 2)
    assert r["total"] == 1800
    assert r["total_formatted"] == "1 800 ₽"


def test_calculate_with_extras():
    r = calculate_order("cake", 2, flavor="rich", decor=True)
    assert r["total"] > 1800


def test_calculate_min_quantity():
    r = calculate_order("cupcake", 1)  # меньше минимума 6
    assert r["quantity"] == 6


def test_calculate_invalid_category():
    with pytest.raises(ValueError):
        calculate_order("pie", 1)


def test_validate_ok():
    r = validate_order({
        "category": "Торт",
        "email": "a@b.ru",
        "phone": "+7 (999) 123-45-67",
        "description": "Торт на юбилей"
    })
    assert r["ok"] is True


def test_validate_empty():
    r = validate_order({})
    assert r["ok"] is False


def test_validate_bad_email():
    r = validate_order({
        "category": "Торт",
        "email": "not-an-email",
        "phone": "+7 (999) 123-45-67",
        "description": "x"
    })
    assert r["ok"] is False
    assert "почт" in r["message"].lower()


def test_catalog_cakes():
    page = render_category("cakes")
    assert page["title"] == "Торты на заказ"
    assert len(page["works"]) >= 2
    assert "Коржи" in page["flavors"]


def test_catalog_unknown():
    assert render_category("unknown") == {}
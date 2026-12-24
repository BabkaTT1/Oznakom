from flask import Flask, jsonify, request
from flask_cors import CORS

from algorithms import calculate_order, validate_order
from catalog import render_category

app = Flask(__name__)
CORS(app) 


@app.post("/api/calculate")
def api_calculate():
    data = request.get_json(force=True)
    try:
        result = calculate_order(
            category=data.get("category", "cake"),
            quantity=float(data.get("quantity", 1)),
            flavor=data.get("flavor", "classic"),
            decor=bool(data.get("decor")),
            urgent=bool(data.get("urgent")),
            inscription=bool(data.get("inscription")),
            berries=bool(data.get("berries")),
            pack=bool(data.get("pack")),
        )
        return jsonify(result)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.post("/api/validate")
def api_validate():
    data = request.get_json(force=True)
    return jsonify(validate_order(data))


@app.get("/api/catalog/<key>")
def api_catalog(key: str):
    page = render_category(key)
    if not page:
        return jsonify({"error": "Категория не найдена"}), 404
    return jsonify(page)


if __name__ == "__main__":
    app.run(port=5000, debug=True)
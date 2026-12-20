from collections import Counter
from fastapi import FastAPI, HTTPException
import uvicorn

# Категории услуг
categories = [
    {"id": 1, "name": "Стрижки и укладки"},
    {"id": 2, "name": "Маникюр и педикюр"},
    {"id": 3, "name": "Брови и ресницы"},
    {"id": 4, "name": "Спа-процедуры"},
]

# Услуги — у каждой есть ссылка на категорию (category_id)
services = [
    {"id": 1, "name": "Женская стрижка", "category_id": 1, "price": 1500},
    {"id": 2, "name": "Мужская стрижка", "category_id": 1, "price": 1000},
    # ...
]

class Category:
    def __init__(self, category_id: int, name: str):
        self.id = category_id
        self.name = name


class Service:
    def __init__(self, service_id: int, name: str, category_id: int, price: int):
        self.id = service_id
        self.name = name
        self.category_id = category_id
        self.price = price

app = FastAPI()

# ─────────────────────────────────────────────
# Задание 1. Список категорий с количеством услуг
# GET /categories
# ─────────────────────────────────────────────
@app.get("/categories")
def list_categories():
    counts = Counter(service["category_id"] for service in services)

    return [
        {
            "id": category["id"],
            "name": category["name"],
            "servicesCount": counts.get(category["id"], 0),
        }
        for category in categories
    ]


# ─────────────────────────────────────────────
# Задание 2. Информация о конкретной категории
# GET /categories/{category_id}
# ─────────────────────────────────────────────
@app.get("/categories/{category_id}")
def get_category(category_id: int):
    category = next(
        (c for c in categories if c["id"] == category_id),
        None,
    )
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    services_count = sum(
        1 for service in services
        if service["category_id"] == category_id
    )

    return {
        "id": category["id"],
        "name": category["name"],
        "servicesCount": services_count,
    }
import json
from pathlib import Path


def load_suppliers():

    file_path = Path(__file__).parent.parent / "data" / "suppliers.json"

    with open(file_path, "r") as file:
        return json.load(file)


def test_suppliers_count():
    suppliers = load_suppliers()

    assert len(suppliers) == 8


def test_required_fields():

    suppliers = load_suppliers()

    required_fields = [
        "id", "name", "country", "industry", "company_type"
    ]

    for supplier in suppliers:
        for field in required_fields:
            assert field in supplier, (
                f"Supplier {supplier.get('id')} missing {field}"
            )


def test_revenue_is_numeric_or_none():
    suppliers = load_suppliers()

    for supplier in suppliers:
        revenue = supplier["revenue_usd"]

        assert revenue is None or (
            isinstance(revenue, (int, float))
            and not isinstance(revenue, bool)
        )
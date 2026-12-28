
import json
from pathlib import Path


def load_suppliers():
    file_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "suppliers.json"
    )

    with open(file_path, "r") as file:
        return json.load(file)


def search_suppliers(
    industry: str | None = None,
    country: str | None = None,
    company_type: str | None = None,
    minimum_revenue: float | None = None
):
    if minimum_revenue is not None and minimum_revenue < 0:
        raise ValueError("Minimum revenue cannot be negative")
    
    suppliers = load_suppliers()
    results = []

    for supplier in suppliers:

        if industry and industry.lower() not in supplier["industry"].lower():
            continue

        if country and country.lower() != supplier["country"].lower():
            continue

        if company_type and company_type.lower() != supplier["company_type"].lower():
            continue

        revenue = supplier["revenue_usd"]

        if minimum_revenue is not None:
            if revenue is None or revenue < minimum_revenue:
                continue

        results.append(supplier)

    return {
        "total": len(results),
        "results": results
    }

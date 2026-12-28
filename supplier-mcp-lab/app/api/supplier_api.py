
from fastapi import FastAPI, Query

from app.services.supplier_service import search_suppliers

app = FastAPI(title="Dummy Supplier Search API")


@app.get("/suppliers/search")
def supplier_search(
    industry: str | None = None,
    country: str | None = None,
    company_type: str | None = None,
    minimum_revenue: float | None = Query(default=None, ge=0)
):
    return search_suppliers(
        industry=industry,
        country=country,
        company_type=company_type,
        minimum_revenue=minimum_revenue
    )


from mcp.server.fastmcp import FastMCP

from app.services.supplier_service import search_suppliers as search_supplier_data


mcp = FastMCP("Supplier Search Server")


@mcp.tool()
def search_suppliers(
    industry: str | None = None,
    country: str | None = None,
    company_type: str | None = None,
    minimum_revenue: float | None = None
) -> dict:
    """
    Search suppliers using industry, country, company type
    and minimum annual revenue filters.
    """

    return search_supplier_data(
        industry=industry,
        country=country,
        company_type=company_type,
        minimum_revenue=minimum_revenue
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")

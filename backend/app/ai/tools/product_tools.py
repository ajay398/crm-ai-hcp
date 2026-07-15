import json

from langchain.tools import tool

from app.database.database import SessionLocal
from app.services.product_service import ProductService


@tool
def search_product(query: str) -> str:
    """
    Search products by
    name, brand or category.
    """

    db = SessionLocal()

    try:

        service = ProductService(db)

        products, _ = service.list_products(
            page=1,
            size=10,
            search=query,
        )

        if not products:

            return json.dumps(
                {
                    "tool": "search_product",
                    "success": False,
                    "message": "No product found.",
                    "data": [],
                }
            )

        results = []

        for product in products:

            results.append(
                {
                    "id": product.id,
                    "name": product.name,
                    "brand": product.brand,
                    "category": product.category,
                }
            )

        return json.dumps(
            {
                "tool": "search_product",
                "success": True,
                "message": "Products found successfully.",
                "data": results,
            }
        )

    except Exception as e:

        return json.dumps(
            {
                "tool": "search_product",
                "success": False,
                "message": str(e),
                "data": [],
            }
        )

    finally:

        db.close()
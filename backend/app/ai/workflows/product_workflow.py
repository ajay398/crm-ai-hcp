from app.services.product_service import ProductService


class ProductWorkflow:

    def __init__(self, db):
        self.service = ProductService(db)

    def execute(self, message: str):

        words = message.split()

        query = words[-1]

        products, _ = self.service.list_products(
            page=1,
            size=10,
            search=query,
        )

        if not products:
            return {
                "success": False,
                "message": "No product found."
            }

        product = products[0]

        return {
            "success": True,
            "data": {
                "id": product.id,
                "name": product.name,
                "brand": product.brand,
                "category": product.category,
            },
        }
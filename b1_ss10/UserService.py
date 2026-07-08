from models import ProductModel

def create_product(db, product):
    new_product = ProductModel(
        sku=product.sku,
        name=product.name,
        price=product.price
    )

    db.add(new_product)
    db.commit()
    db.close()

    return {
        "message": "Tạo thành công",
        "data": {
            "sku": product.sku,
            "name": product.name
        }
    }
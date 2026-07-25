from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:
    """
    Repository class for Product database operations.
    """

    @staticmethod
    def create(db: Session, product: Product) -> Product:
        """
        Save a new product.
        """
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def get_all(db: Session) -> list[Product]:
        """
        Retrieve all products.
        """
        return (
            db.query(Product)
            .order_by(Product.id.desc())
            .all()
        )

    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product | None:
        """
        Retrieve product by ID.
        """
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    @staticmethod
    def get_by_sku(db: Session, sku: str) -> Product | None:
        """
        Retrieve product by SKU.
        """
        return (
            db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    @staticmethod
    def update(db: Session, product: Product) -> Product:
        """
        Update an existing product.
        """
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete(db: Session, product: Product) -> None:
        """
        Delete a product.
        """
        db.delete(product)
        db.commit()
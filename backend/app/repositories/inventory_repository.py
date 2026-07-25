from sqlalchemy.orm import Session

from app.models.inventory_transaction import InventoryTransaction
from app.models.product import Product


class InventoryRepository:
    """
    Repository class for Inventory database operations.
    """

    @staticmethod
    def create_transaction(
        db: Session,
        transaction: InventoryTransaction,
    ) -> InventoryTransaction:
        """
        Save inventory transaction.
        """
        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        return transaction

    @staticmethod
    def get_all_transactions(
        db: Session,
    ) -> list[InventoryTransaction]:
        """
        Get complete inventory history.
        """
        return (
            db.query(InventoryTransaction)
            .order_by(
                InventoryTransaction.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_product_history(
        db: Session,
        product_id: int,
    ) -> list[InventoryTransaction]:
        """
        Get inventory history of one product.
        """
        return (
            db.query(InventoryTransaction)
            .filter(
                InventoryTransaction.product_id == product_id
            )
            .order_by(
                InventoryTransaction.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_product(
        db: Session,
        product_id: int,
    ) -> Product | None:
        """
        Get product by ID.
        """
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    @staticmethod
    def update_product(
        db: Session,
        product: Product,
    ) -> Product:
        """
        Update product stock.
        """
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def get_low_stock_products(
        db: Session,
    ) -> list[Product]:
        """
        Products whose stock is at or below minimum stock.
        """
        return (
            db.query(Product)
            .filter(
                Product.stock <= Product.minimum_stock,
                Product.is_active == True,
            )
            .all()
        )

    @staticmethod
    def get_out_of_stock_products(
        db: Session,
    ) -> list[Product]:
        """
        Products whose stock is zero.
        """
        return (
            db.query(Product)
            .filter(
                Product.stock == 0,
                Product.is_active == True,
            )
            .all()
        )
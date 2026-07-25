from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.inventory_transaction import InventoryTransaction
from app.models.user import User
from app.repositories.inventory_repository import InventoryRepository
from app.schemas.inventory import (
    StockInRequest,
    StockOutRequest,
)


class InventoryService:
    """
    Business logic for inventory management.
    """

    @staticmethod
    def stock_in(
        db: Session,
        data: StockInRequest,
        current_user: User,
    ):
        """
        Add stock to a product.
        """

        product = InventoryRepository.get_product(
            db,
            data.product_id,
        )

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        previous_stock = product.stock
        new_stock = previous_stock + data.quantity

        product.stock = new_stock

        InventoryRepository.update_product(
            db,
            product,
        )

        transaction = InventoryTransaction(
            product_id=product.id,
            transaction_type="STOCK_IN",
            quantity=data.quantity,
            previous_stock=previous_stock,
            new_stock=new_stock,
            remarks=data.remarks,
            created_by=current_user.id,
        )

        return InventoryRepository.create_transaction(
            db,
            transaction,
        )

    @staticmethod
    def stock_out(
        db: Session,
        data: StockOutRequest,
        current_user: User,
    ):
        """
        Remove stock from a product.
        """

        product = InventoryRepository.get_product(
            db,
            data.product_id,
        )

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        if product.stock < data.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient stock.",
            )

        previous_stock = product.stock
        new_stock = previous_stock - data.quantity

        product.stock = new_stock

        InventoryRepository.update_product(
            db,
            product,
        )

        transaction = InventoryTransaction(
            product_id=product.id,
            transaction_type="STOCK_OUT",
            quantity=data.quantity,
            previous_stock=previous_stock,
            new_stock=new_stock,
            remarks=data.remarks,
            created_by=current_user.id,
        )

        return InventoryRepository.create_transaction(
            db,
            transaction,
        )

    @staticmethod
    def get_history(db: Session):
        """
        Return all inventory transactions.
        """
        return InventoryRepository.get_all_transactions(db)

    @staticmethod
    def get_product_history(
        db: Session,
        product_id: int,
    ):
        """
        Return inventory history for a product.
        """
        return InventoryRepository.get_product_history(
            db,
            product_id,
        )

    @staticmethod
    def get_low_stock_products(db: Session):
        """
        Return products with low stock.
        """
        return InventoryRepository.get_low_stock_products(
            db
        )

    @staticmethod
    def get_out_of_stock_products(db: Session):
        """
        Return products that are out of stock.
        """
        return InventoryRepository.get_out_of_stock_products(
            db
        )
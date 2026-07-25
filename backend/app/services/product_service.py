from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    """
    Service layer for Product business logic.
    """

    @staticmethod
    def create_product(db: Session, data: ProductCreate) -> Product:
        """
        Create a new product.
        """

        # Check if SKU already exists
        existing_product = ProductRepository.get_by_sku(db, data.sku)

        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Product SKU already exists.",
            )

        # Validate selling price
        if data.selling_price < data.purchase_price:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Selling price cannot be less than purchase price.",
            )

        product = Product(
            name=data.name,
            category=data.category,
            brand=data.brand,
            sku=data.sku,
            barcode=data.barcode,
            purchase_price=data.purchase_price,
            selling_price=data.selling_price,
            stock=data.stock,
            minimum_stock=data.minimum_stock,
            unit=data.unit,
            description=data.description,
            image_url=data.image_url,
        )

        return ProductRepository.create(db, product)

    @staticmethod
    def get_products(db: Session):
        """
        Return all products.
        """
        return ProductRepository.get_all(db)

    @staticmethod
    def get_product(db: Session, product_id: int):
        """
        Return a product by ID.
        """

        product = ProductRepository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        return product

    @staticmethod
    def update_product(
        db: Session,
        product_id: int,
        data: ProductUpdate,
    ):
        """
        Update product.
        """

        product = ProductRepository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        if data.selling_price < data.purchase_price:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Selling price cannot be less than purchase price.",
            )

        product.name = data.name
        product.category = data.category
        product.brand = data.brand
        product.sku = data.sku
        product.barcode = data.barcode
        product.purchase_price = data.purchase_price
        product.selling_price = data.selling_price
        product.stock = data.stock
        product.minimum_stock = data.minimum_stock
        product.unit = data.unit
        product.description = data.description
        product.image_url = data.image_url

        return ProductRepository.update(db, product)

    @staticmethod
    def delete_product(
        db: Session,
        product_id: int,
    ):
        """
        Delete product.
        """

        product = ProductRepository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        ProductRepository.delete(db, product)

        return {
            "message": "Product deleted successfully."
        }
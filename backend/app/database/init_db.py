from app.database.base import Base
from app.database.database import engine

# Import models so SQLAlchemy registers them
from app.models.user import User
from app.models.product import Product
from app.models.inventory_transaction import InventoryTransaction


def create_tables():
    Base.metadata.create_all(bind=engine)
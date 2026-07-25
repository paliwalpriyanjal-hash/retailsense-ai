from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies.admin import require_admin
from app.models.user import User
from app.schemas.inventory import (
    InventoryResponse,
    StockInRequest,
    StockOutRequest,
)
from app.services.inventory_service import InventoryService

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
)


@router.post(
    "/stock-in",
    response_model=InventoryResponse,
)
def stock_in(
    data: StockInRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.stock_in(
        db=db,
        data=data,
        current_user=current_user,
    )


@router.post(
    "/stock-out",
    response_model=InventoryResponse,
)
def stock_out(
    data: StockOutRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.stock_out(
        db=db,
        data=data,
        current_user=current_user,
    )


@router.get(
    "/history",
    response_model=list[InventoryResponse],
)
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.get_history(db)


@router.get(
    "/product/{product_id}",
    response_model=list[InventoryResponse],
)
def get_product_history(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.get_product_history(
        db=db,
        product_id=product_id,
    )


@router.get("/low-stock")
def get_low_stock_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.get_low_stock_products(db)


@router.get("/out-of-stock")
def get_out_of_stock_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    return InventoryService.get_out_of_stock_products(db)
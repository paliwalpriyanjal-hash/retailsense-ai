from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# ==========================================
# Base Inventory Schema
# ==========================================

class InventoryBase(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    remarks: Optional[str] = Field(
        default=None,
        max_length=255,
    )


# ==========================================
# Stock In
# ==========================================

class StockInRequest(InventoryBase):
    pass


# ==========================================
# Stock Out
# ==========================================

class StockOutRequest(InventoryBase):
    pass


# ==========================================
# Inventory Response
# ==========================================

class InventoryResponse(BaseModel):
    id: int

    product_id: int

    transaction_type: str

    quantity: int

    previous_stock: int

    new_stock: int

    remarks: Optional[str]

    created_by: int

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
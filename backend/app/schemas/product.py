from pydantic import BaseModel, ConfigDict, Field


# ==========================================
# Base Product Schema
# ==========================================

class ProductBase(BaseModel):
    name: str = Field(..., max_length=150)
    category: str = Field(..., max_length=100)
    brand: str | None = Field(default=None, max_length=100)
    sku: str = Field(..., max_length=50)
    barcode: str | None = Field(default=None, max_length=100)

    purchase_price: float = Field(..., ge=0)
    selling_price: float = Field(..., ge=0)

    stock: int = Field(default=0, ge=0)
    minimum_stock: int = Field(default=5, ge=0)

    unit: str = Field(default="pcs", max_length=20)

    description: str | None = Field(default=None, max_length=500)
    image_url: str | None = None


# ==========================================
# Create Product
# ==========================================

class ProductCreate(ProductBase):
    pass


# ==========================================
# Update Product
# ==========================================

class ProductUpdate(ProductBase):
    pass


# ==========================================
# Product Response
# ==========================================

class ProductResponse(ProductBase):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
from pydantic import BaseModel, Field
from datetime import datetime

# Schema untuk membuat data pengunjung baru, digunakan untuk request body pada endpoint POST /users
class UserCreate(BaseModel):
    nama: str = Field(..., example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    instansi: str = Field(..., example="PT. XYZ", description="Instansi pengunjung", min_length=1, max_length=200)
    
class UserCreateResponse(BaseModel):
    id: int
    nama: str
    instansi: str
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
    
class UserUpdate(BaseModel):
    id: int = Field(..., example=1, description="ID pengunjung yang akan diupdate")
    nama: str = Field(None, example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    instansi: str = Field(None, example="PT. XYZ", description="Instansi pengunjung", min_length=1, max_length=200)
    
class UserUpdateResponse(BaseModel):
    id: int
    nama: str
    instansi: str
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
from pydantic import BaseModel, Field
from datetime import datetime

class UserListResponse(BaseModel):
    id: int
    nama: str
    username: str
    role: str
    created_at: datetime
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class UserDetailResponse(BaseModel):
    id: int
    nama: str
    username: str
    role: str
    created_at: datetime
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

# Schema untuk membuat data pengunjung baru, digunakan untuk request body pada endpoint POST /users
class UserCreate(BaseModel):
    nama: str = Field(..., example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    username: str = Field(..., example="john_doe", description="Username pengguna", min_length=1, max_length=100)
    password: str = Field(..., example="password123", description="Password pengguna", min_length=6, max_length=512)
    role: str = Field(..., example="admin", description="Role pengguna", min_length=1, max_length=50)

class UserCreateResponse(BaseModel):
    id: int
    nama: str
    username: str
    role: str
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class UserUpdate(BaseModel):
    id: int = Field(..., example=1, description="ID pengunjung yang akan diupdate")
    nama: str = Field(None, example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    username: str = Field(None, example="john_doe", description="Username pengguna", min_length=1, max_length=100)
    role: str = Field(None, example="admin", description="Role pengguna", min_length=1, max_length=50)

class UserUpdateResponse(BaseModel):
    id: int
    nama: str
    username: str
    role: str
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class UserDelete(BaseModel):
    id: int
    message: str = Field(..., example="User deleted successfully", description="Pesan konfirmasi penghapusan pengguna")
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
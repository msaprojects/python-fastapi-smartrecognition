from pydantic import BaseModel, Field
from datetime import datetime

class PengunjungListByEventResponse(BaseModel):
    id: int
    nama: str
    email: str
    nomor_telepon: str
    alamat: str
    instansi: str
    user_created_by: str
    created_at: datetime
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class PengunjungDetailResponse(BaseModel):
    id: int
    nama: str
    email: str
    nomor_telepon: str
    alamat: str
    instansi: str
    added_by: str
    user_id: int
    created_at: datetime
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class PengunjungCreate(BaseModel):
    nama: str = Field(..., example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    email: str = Field(..., example="johndoe@example.com", description="Email pengunjung", max_length=100)
    nomor_telepon: str | None = Field(None, example="08123456789", description="Nomor telepon pengunjung", max_length=20)
    alamat: str | None = Field(None, example="Jl. Contoh No. 123", description="Alamat pengunjung", max_length=200)
    instansi: str | None = Field(None, example="Instansi Contoh", description="Instansi pengunjung", max_length=100)
    user_id: int = Field(..., example=1, description="ID pengguna yang membuat data pengunjung")
    
class PengunjungCreateResponse(BaseModel):
    id: int
    nama: str
    email: str
    nomor_telepon: str | None
    alamat: str | None
    instansi: str | None
    user_id: int
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class PengunjungUpdate(BaseModel):
    id: int = Field(..., example=1, description="ID pengunjung yang akan diupdate")
    nama: str | None = Field(None, example="John Doe", description="Nama lengkap pengunjung", min_length=1, max_length=100)
    email: str | None = Field(None, example="johndoe@example.com", description="Email pengunjung", max_length=100)
    nomor_telepon: str | None = Field(None, example="08123456789", description="Nomor telepon pengunjung", max_length=20)
    alamat: str | None = Field(None, example="Jl. Contoh No. 123", description="Alamat pengunjung", max_length=200)
    instansi: str | None = Field(None, example="Instansi Contoh", description="Instansi pengunjung", max_length=100)
    user_id: int | None = Field(None, example=1, description="ID pengguna yang membuat data pengunjung")

class PengunjungUpdateResponse(BaseModel):
    id: int
    nama: str
    email: str
    nomor_telepon: str | None
    alamat: str | None
    instansi: str | None
    user_id: int
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
from pydantic import BaseModel, Field
from datetime import datetime


class EventListResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    address: str
    start_time: datetime
    end_time: datetime
    is_active: int
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class EventDetailResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    address: str
    start_time: datetime
    end_time: datetime
    is_active: int
    created_at: datetime
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class EventCreate(BaseModel):
    name: str = Field(..., example="Event Name", description="Nama acara", min_length=1, max_length=100)
    description: str | None = Field(None, example="Event Description", description="Deskripsi acara", max_length=500)
    address: str = Field(..., example="Event Address", description="Alamat acara", min_length=1, max_length=200)
    start_time: datetime = Field(..., example="2024-01-01T10:00:00Z", description="Waktu mulai acara")
    end_time: datetime = Field(..., example="2024-01-01T12:00:00Z", description="Waktu berakhir acara")
    is_active: int = Field(1, example=1, description="Status aktif acara (1 untuk aktif, 0 untuk tidak aktif)")
    
class EventCreateResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    address: str
    start_time: datetime
    end_time: datetime
    is_active: int
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class EventUpdate(BaseModel):
    id: int = Field(..., example=1, description="ID acara yang akan diupdate")
    name: str | None = Field(None, example="Event Name", description="Nama acara", min_length=1, max_length=100)
    description: str | None = Field(None, example="Event Description", description="Deskripsi acara", max_length=500)
    address: str | None = Field(None, example="Event Address", description="Alamat acara", min_length=1, max_length=200)
    start_time: datetime | None = Field(None, example="2024-01-01T10:00:00Z", description="Waktu mulai acara")
    end_time: datetime | None = Field(None, example="2024-01-01T12:00:00Z", description="Waktu berakhir acara")
    is_active: int | None = Field(None, example=1, description="Status aktif acara (1 untuk aktif, 0 untuk tidak aktif)")
    
class EventUpdateResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    address: str
    start_time: datetime
    end_time: datetime
    is_active: int
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
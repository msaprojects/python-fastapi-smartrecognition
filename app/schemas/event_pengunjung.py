from pydantic import BaseModel, Field
from datetime import datetime

class EventByPengunjungListResponse(BaseModel):
    id: int
    event_id: int
    pengunjung_id: int
    event_name: str
    pengunjung_nama: str
    pengunjung_instansi: str
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
    
class EventPengunjungCreate(BaseModel):
    event_id: int = Field(..., example=1, description="ID acara yang akan dihubungkan dengan pengunjung")
    pengunjung_id: int = Field(..., example=1, description="ID pengunjung yang akan dihubungkan dengan acara")
    keterangan: str | None = Field(None, example="Keterangan tambahan", description="Keterangan tambahan terkait hubungan acara dan pengunjung", max_length=500)

class EventPengunjungCreateResponse(BaseModel):
    id: int
    event_id: int
    pengunjung_id: int
    keterangan: str | None = None
    created_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }

class EventPengunjungUpdate(BaseModel):
    id: int = Field(..., example=1, description="ID hubungan acara dan pengunjung yang akan diupdate")
    event_id: int | None = Field(None, example=1, description="ID acara yang akan dihubungkan dengan pengunjung")
    pengunjung_id: int | None = Field(None, example=1, description="ID pengunjung yang akan dihubungkan dengan acara")
    keterangan: str | None = Field(None, example="Keterangan tambahan", description="Keterangan tambahan terkait hubungan acara dan pengunjung", max_length=500)

class EventPengunjungUpdateResponse(BaseModel):
    id: int
    event_id: int
    pengunjung_id: int
    keterangan: str | None = None
    updated_at: datetime
    model_config = {
        "from_attributes": True  # Mengizinkan pembuatan model dari objek ORM
    }
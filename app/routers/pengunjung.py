from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.pengunjung import PengunjungModel
from app.schemas.pengunjung import PengunjungCreate, PengunjungUpdate, PengunjungCreateResponse

router = APIRouter(prefix="/pengunjung", tags=["pengunjung"])

# get all pengunjung data
@router.get('/', response_model=list[PengunjungModel], status_code=status.HTTP_200_OK)
def list_pengunjung(db: Session = Depends(get_db)):
    pengunjung_list = db.query(PengunjungModel).all()
    return pengunjung_list

# get detail of pengunjung by id
@router.get('/{pengunjung_id}', response_model=PengunjungModel, status_code=status.HTTP_200_OK)
def get_pengunjung(pengunjung_id: int, db: Session = Depends(get_db)):
    pengunjung = db.query(PengunjungModel).filter(PengunjungModel.id == pengunjung_id).first()
    if not pengunjung:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pengunjung not found")
    return pengunjung

# update pengunjung data by id
@router.patch("/{pengunjung_id}", response_model=PengunjungModel, status_code=status.HTTP_200_OK)
def update_pengunjung(pengunjung_id: int, pengunjung_update: PengunjungUpdate, db: Session = Depends(get_db)):
    pengunjung = db.query(PengunjungModel).filter(PengunjungModel.id == pengunjung_id).first()
    if not pengunjung:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pengunjung not found")
    
    # update pengunjung data
    if pengunjung_update.nama is not None:
        pengunjung.nama = pengunjung_update.nama
    if pengunjung_update.email is not None:
        pengunjung.email = pengunjung_update.email
    if pengunjung_update.nomor_telepon is not None:
        pengunjung.nomor_telepon = pengunjung_update.nomor_telepon
    if pengunjung_update.alamat is not None:
        pengunjung.alamat = pengunjung_update.alamat
    if pengunjung_update.instansi is not None:
        pengunjung.instansi = pengunjung_update.instansi
    if pengunjung_update.user_id is not None:
        pengunjung.user_id = pengunjung_update.user_id
    
    db.commit()
    db.refresh(pengunjung)
    return pengunjung
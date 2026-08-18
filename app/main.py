from fastapi import FastAPI
from app.routers import user
from app.routers import event

# Inisialisasi aplikasi FastAPI
app = FastAPI(title="My FastAPI Backend", version="1.0.0")

app.include_router(user.router)  # Menggunakan router dari app/routers/user.py
app.include_router(event.router)  # Menggunakan router dari app/routers/event.py

@app.get("/")
def read_root():
    return {"message": "FastAPI Backend is running successfully!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
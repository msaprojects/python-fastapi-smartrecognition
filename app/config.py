from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Pydantic otomatis membaca variabel ini dari .env dengan tipe data yang sesuai
    DATABASE_URL: str
    SECRET_KEY: str

    # Konfigurasi agar membaca file .env
    # model_config = SettingsConfigDict(env_file=".env")
     # Tambahkan atau pastikan baris extra="ignore" ini tertulis dengan benar
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

# Buat instance objek settings agar bisa di-import di file lain
settings = Settings()

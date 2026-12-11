# config.py
# Semua konfigurasi rahasia dibaca dari environment variable.
# Saat development, nilainya diambil dari file .env (tidak di-push ke GitHub).
# Saat deploy, nilainya diisi di dashboard cloud platform.

import os
from datetime import timedelta

from dotenv import load_dotenv
from sqlalchemy.engine import URL
from sqlalchemy.pool import NullPool

load_dotenv()  # membaca file .env bila ada


def wajib(nama):
    """Mengambil environment variable yang wajib ada; berhenti dengan pesan jelas bila kosong."""
    nilai = os.environ.get(nama, "").strip()
    if not nilai:
        raise RuntimeError(
            f"Environment variable {nama} belum diisi. "
            "Salin .env.example menjadi .env lalu isi nilainya, "
            "atau jalankan: python buat_env.py"
        )
    return nilai


def kunci_rahasia(nama):
    """Kunci rahasia harus panjang dan acak (minimal 32 karakter)."""
    nilai = wajib(nama)
    if len(nilai) < 32:
        raise RuntimeError(
            f"{nama} terlalu pendek (minimal 32 karakter). "
            'Buat yang baru: python -c "import secrets; print(secrets.token_hex(32))"'
        )
    return nilai


def url_database():
    """Menyusun alamat koneksi MySQL dari variabel terpisah.
    Dirakit lewat URL.create supaya karakter khusus pada password (@ : / # dll.) otomatis diamankan."""
    return URL.create(
        drivername="mysql+pymysql",
        username=wajib("DB_USER"),
        password=os.environ.get("DB_PASSWORD", ""),  # boleh kosong (root Laragon tanpa password)
        host=wajib("DB_HOST"),
        port=int(os.environ.get("DB_PORT", "3306")),
        database=wajib("DB_NAME"),
        query={"charset": "utf8mb4"},
    )


class Config:
    SECRET_KEY = kunci_rahasia("SECRET_KEY")              # menandatangani cookie session dan token CSRF
    JWT_SECRET_KEY = kunci_rahasia("JWT_SECRET_KEY")      # menandatangani token JWT
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)         # token kedaluwarsa dalam 1 jam

    # Cookie session yang lebih aman
    SESSION_COOKIE_HTTPONLY = True                        # tidak bisa dibaca JavaScript
    SESSION_COOKIE_SAMESITE = "Lax"                       # tidak ikut terkirim dari situs lain
    # Cookie Secure hanya terkirim lewat HTTPS: isi SESSION_COOKIE_SECURE=1 di server produksi
    SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "0") == "1"

    # Database (lokal: MySQL Laragon, online: filess.io)
    SQLALCHEMY_DATABASE_URI = url_database()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        # Serverless: tiap request membuka koneksi lalu menutupnya. Cocok untuk batas koneksi filess.io yang kecil
        "poolclass": NullPool,
        "connect_args": {"connect_timeout": 10},
    }
    
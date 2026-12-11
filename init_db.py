# init_db.py
# Membuat tabel di database dan mengisi data awal matakuliah.
# Aman dijalankan berulang kali: data awal hanya dimasukkan bila tabel matakuliah masih kosong.
#
#   python init_db.py            membuat tabel dan mengisi data awal
#   python init_db.py --reset    HAPUS semua tabel, lalu buat ulang (data hilang)
#
# Database yang dituju ditentukan oleh DB_HOST, DB_NAME, dst. di file .env
# (Laragon di komputer sendiri, atau filess.io bila nilainya diganti).

import sys

from app import app
from data import MATAKULIAH
from extensions import db
from models import Matakuliah


def main():
    with app.app_context():
        alamat = db.engine.url
        print(f"Database tujuan: {alamat.host}:{alamat.port}/{alamat.database} (user: {alamat.username})")

        if "--reset" in sys.argv:
            if input("Semua tabel akan DIHAPUS. Lanjut? (y/n): ").strip().lower() != "y":
                print("Dibatalkan.")
                return
            db.drop_all()
            print("Semua tabel dihapus.")

        db.create_all()
        print("Tabel siap.")

        jumlah = db.session.scalar(db.select(db.func.count()).select_from(Matakuliah))
        if jumlah == 0:
            db.session.add_all([Matakuliah(**mk) for mk in MATAKULIAH])
            db.session.commit()
            print(f"Data awal dimasukkan: {len(MATAKULIAH)} matakuliah.")
        else:
            print(f"Tabel matakuliah sudah berisi {jumlah} data, data awal dilewati.")


if __name__ == "__main__":
    main()

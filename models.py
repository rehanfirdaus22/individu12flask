# models.py
# Tabel database didefinisikan sebagai class (ORM SQLAlchemy).

from datetime import datetime, timedelta, timezone

from extensions import db

WIB = timezone(timedelta(hours=7))


def sekarang_wib():
    """Waktu sekarang dalam WIB. Server cloud biasanya memakai UTC, jadi dikonversi dulu."""
    return datetime.now(WIB).replace(tzinfo=None)


class Matakuliah(db.Model):
    __tablename__ = "matakuliah"

    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    nilai = db.Column(db.String(2), nullable=False)

    # Nama yang sama boleh ada di semester berbeda, tetapi tidak di semester yang sama
    __table_args__ = (
        db.UniqueConstraint("nama", "semester", name="uq_matakuliah_nama_semester"),
    )

    def to_dict(self):
        return {"id": self.id, "nama": self.nama, "semester": self.semester, "nilai": self.nilai}


class Pesan(db.Model):
    __tablename__ = "pesan"

    id = db.Column(db.Integer, primary_key=True)
    waktu = db.Column(db.DateTime, nullable=False, default=sekarang_wib)
    username = db.Column(db.String(50), nullable=True, index=True)  # kosong bila pengirim belum login
    nama = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    telepon = db.Column(db.String(20), nullable=False, default="-")
    subjek = db.Column(db.String(30), nullable=False)
    pesan = db.Column(db.Text, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "waktu": self.waktu.isoformat(timespec="minutes"),
            "username": self.username,
            "nama": self.nama,
            "email": self.email,
            "telepon": self.telepon,
            "subjek": self.subjek,
            "pesan": self.pesan,
        }

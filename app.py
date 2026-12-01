# app.py
# Tugas Individu 6: website profil (Tugas Individu 1-2) diintegrasikan ke Flask.
# Halaman: Beranda, Pencapaian, Dashboard Admin, dan Data Matakuliah (admin).

from datetime import datetime

from flask import Flask, abort, flash, redirect, render_template, url_for
from flask_wtf.csrf import CSRFError, CSRFProtect

from data import BOBOT_NILAI, MATAKULIAH, PESAN_MASUK
from forms import KontakForm, MatakuliahForm

app = Flask(__name__)

# Kunci rahasia wajib ada untuk flash() dan token CSRF.
# Untuk produksi, simpan di environment variable (dibahas di pertemuan 13).
app.config["SECRET_KEY"] = "ganti-dengan-kunci-acak-milikmu"

# Melindungi semua request POST dengan token CSRF, termasuk form HTML biasa (tanpa FlaskForm)
csrf = CSRFProtect(app)

NAMA_SITUS = "Profil Rehan Firdaus"

# Warna lencana Bootstrap untuk tiap nilai
WARNA_NILAI = {
    "A": "success", "AB": "primary", "B": "secondary",
    "BC": "info", "C": "warning", "D": "danger", "E": "dark",
}


# ---------- Filter dan variabel global untuk template ----------
@app.template_filter("warna_nilai")
def warna_nilai(nilai):
    """{{ 'AB' | warna_nilai }} menghasilkan nama warna Bootstrap, misalnya 'primary'."""
    return WARNA_NILAI.get(nilai, "secondary")


@app.context_processor
def data_global():
    return {"nama_situs": NAMA_SITUS}


# ---------- Fungsi bantu ----------
def hitung_statistik():
    """Menghitung ringkasan untuk stat card di dashboard."""
    total = len(MATAKULIAH)
    rata_bobot = sum(BOBOT_NILAI[mk["nilai"]] for mk in MATAKULIAH) / total if total else 0
    jumlah_a = sum(1 for mk in MATAKULIAH if mk["nilai"] == "A")
    jumlah_semester = len({mk["semester"] for mk in MATAKULIAH})

    return [
        {"label": "Total Matakuliah", "nilai": total, "warna": "primary",
         "ket": "yang sudah ditempuh"},
        {"label": "Rata-rata Bobot", "nilai": f"{rata_bobot:.2f}", "warna": "success",
         "ket": "belum memperhitungkan SKS"},
        {"label": "Nilai A", "nilai": jumlah_a, "warna": "warning",
         "ket": "matakuliah bernilai A"},
        {"label": "Semester", "nilai": jumlah_semester, "warna": "info",
         "ket": "semester yang tercatat"},
    ]


def matakuliah_dengan_bobot():
    """Salinan data matakuliah yang ditambah kolom bobot."""
    return [{**mk, "bobot": BOBOT_NILAI[mk["nilai"]]} for mk in MATAKULIAH]


def id_matakuliah_baru():
    return max((mk["id"] for mk in MATAKULIAH), default=0) + 1


# ---------- Route halaman publik ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/pencapaian")
def pencapaian():
    return render_template("pencapaian.html")


# Form 1 (publik): kontak. GET menampilkan form, POST memprosesnya.
@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    form = KontakForm()

    # True hanya jika request POST, semua validator lolos, dan token CSRF benar
    if form.validate_on_submit():
        PESAN_MASUK.append({
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "nama": form.nama.data.strip(),
            "email": form.email.data.strip(),
            "telepon": form.telepon.data or "-",
            "subjek": dict(form.subjek.choices)[form.subjek.data],
            "pesan": form.pesan.data.strip(),
        })
        flash(f"Terima kasih, {form.nama.data.strip()}! Pesanmu sudah terkirim.", "success")
        return redirect(url_for("kontak"))  # PRG: refresh tidak mengirim ulang data

    # GET, atau POST yang gagal validasi: form ditampilkan lagi lengkap dengan pesan error
    return render_template("kontak.html", form=form)


# ---------- Route halaman admin ----------
@app.route("/admin")
def admin_dashboard():
    terbaru = matakuliah_dengan_bobot()[-5:][::-1]  # lima data terakhir, yang terbaru di atas
    return render_template(
        "admin/dashboard.html", statistik=hitung_statistik(), terbaru=terbaru
    )


@app.route("/admin/matakuliah")
def admin_matakuliah():
    return render_template("admin/matakuliah.html", daftar=matakuliah_dengan_bobot())


# Form 2 (admin): tambah matakuliah
@app.route("/admin/matakuliah/tambah", methods=["GET", "POST"])
def admin_tambah_matakuliah():
    form = MatakuliahForm()

    if form.validate_on_submit():
        MATAKULIAH.append({
            "id": id_matakuliah_baru(),
            "nama": form.nama.data.strip().upper(),
            "semester": form.semester.data,
            "nilai": form.nilai.data,
        })
        flash(f'Matakuliah "{form.nama.data.strip().upper()}" berhasil ditambahkan.', "success")
        return redirect(url_for("admin_dashboard"))  # PRG: data baru tampil di tabel dashboard

    return render_template("admin/tambah_matakuliah.html", form=form)


# Form 3 (admin): hapus. Hanya menerima POST dan dilindungi token CSRF dari CSRFProtect.
@app.route("/admin/matakuliah/<int:mk_id>/hapus", methods=["POST"])
def admin_hapus_matakuliah(mk_id):
    for mk in MATAKULIAH:
        if mk["id"] == mk_id:
            MATAKULIAH.remove(mk)
            flash(f'Matakuliah "{mk["nama"]}" telah dihapus.', "warning")
            return redirect(url_for("admin_matakuliah"))
    abort(404)


@app.route("/admin/pesan")
def admin_pesan():
    return render_template("admin/pesan.html", daftar=PESAN_MASUK[::-1])  # terbaru di atas


# ---------- Halaman error ----------
@app.errorhandler(404)
def halaman_tidak_ditemukan(error):
    return render_template("404.html"), 404


# Token CSRF hilang, salah, atau kedaluwarsa
@app.errorhandler(CSRFError)
def csrf_gagal(error):
    return render_template("400.html", alasan=error.description), 400


if __name__ == "__main__":
    app.run(debug=True)
    
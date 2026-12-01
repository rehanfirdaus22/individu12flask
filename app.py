# app.py
# Tugas Individu 6: website profil (Tugas Individu 1-2) diintegrasikan ke Flask.
# Halaman: Beranda, Pencapaian, Dashboard Admin, dan Data Matakuliah (admin).

from flask import Flask, render_template

from data import BOBOT_NILAI, MATAKULIAH

app = Flask(__name__)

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
    rata_bobot = sum(BOBOT_NILAI[mk["nilai"]] for mk in MATAKULIAH) / total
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


# ---------- Route halaman publik ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/pencapaian")
def pencapaian():
    return render_template("pencapaian.html")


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


# ---------- Halaman error ----------
@app.errorhandler(404)
def halaman_tidak_ditemukan(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)

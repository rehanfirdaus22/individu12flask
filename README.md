# Profil Rehan Firdaus (Flask)

Tugas Individu 6: website profil (Tugas Individu 1-2) yang diintegrasikan ke Flask.

## Cara menjalankan

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Buka http://127.0.0.1:5000

## Halaman

| Alamat | Fungsi | Keterangan |
|---|---|---|
| `/` | `index` | Beranda: foto, identitas, dan pintasan |
| `/pencapaian` | `pencapaian` | Tabel nilai interaktif (pencarian, filter, form, hapus) |
| `/admin` | `admin_dashboard` | Dashboard: stat card dan tabel data |
| `/admin/matakuliah` | `admin_matakuliah` | Tabel lengkap data matakuliah |

## Struktur

```
profil_flask/
├── app.py
├── data.py
├── requirements.txt
├── templates/
│   ├── base.html, index.html, pencapaian.html, 404.html
│   ├── partials/ (navbar.html, footer.html)
│   └── admin/ (base_admin.html, dashboard.html, matakuliah.html)
└── static/
    ├── css/hanhan.css
    ├── js/script.js
    └── img/myprofilgw.jpg   <- ganti dengan fotomu
```

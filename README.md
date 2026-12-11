# Profil Rehan Firdaus (Flask + MySQL + Vercel)

Tugas Individu 6 sampai 8: website profil dengan Flask, form (Flask-WTF), login berbasis session,
peran (admin dan member), API dengan token JWT, data di database MySQL, dan deploy ke Vercel.

Pembagian peran:

| Layanan | Fungsi |
|---|---|
| **Laragon** (MySQL) | Database di komputer sendiri, untuk mengembangkan dan menguji |
| **filess.io** | Database online yang dipakai aplikasi di internet |
| **Vercel** | Hosting aplikasi (HTTPS otomatis) |

Aplikasi di Vercel tidak bisa menyambung ke Laragon (hanya ada di komputermu), jadi keduanya dipakai bergantian:
lokal memakai Laragon, online memakai filess.io. Perbedaannya hanya nilai `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`.

## 1. Menjalankan di komputer sendiri (Laragon)

1. Pasang Laragon, buka, lalu klik **Start All** (MySQL harus menyala).
2. Buat database kosong bernama `profil_flask`: klik kanan ikon Laragon > **MySQL > HeidiSQL**, buat session baru
   (user `root`, password kosong), lalu klik kanan > **Create new > Database**, isi nama `profil_flask`,
   collation `utf8mb4_unicode_ci`.
3. Di folder proyek:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python buat_env.py
python init_db.py
python app.py
```

`buat_env.py` membuat file `.env` (kunci acak, password akun uji, dan pengaturan database; tekan Enter untuk bawaan Laragon).
`init_db.py` membuat tabel dan mengisi 15 matakuliah awal. Aman dijalankan berulang.
Buka http://127.0.0.1:5000.

## 2. Database online di filess.io

1. Daftar di filess.io, buat database baru (pilih MySQL atau MariaDB), lalu catat **Host, Port, Database name, Username, Password** dari panelnya.
2. Buat tabel di database itu. Jalankan `init_db.py` dengan nilai filess.io **tanpa mengubah `.env`** (PowerShell):

```
$env:DB_HOST="HOST_DARI_FILESS"
$env:DB_PORT="PORT_DARI_FILESS"
$env:DB_NAME="NAMA_DATABASE"
$env:DB_USER="USERNAME"
$env:DB_PASSWORD="PASSWORD"
python init_db.py
```

   Variabel yang diatur di terminal menimpa isi `.env`, dan hilang saat terminal ditutup. Pastikan baris pertama output
   `Database tujuan:` menampilkan host filess.io, bukan 127.0.0.1.
3. Alternatif bila `init_db.py` tidak bisa menyambung: sambungkan HeidiSQL ke filess.io (isi host, port, user, password),
   pilih databasenya, lalu jalankan isi file `schema.sql` (File > Run SQL file).
4. Jaringan kampus kadang memblokir port database. Bila koneksi gagal (timeout), coba lewat hotspot HP.
5. Paket gratis memiliki batas ukuran dan jumlah koneksi bersamaan, jadi jangan memasukkan data besar.

## 3. Deploy ke Vercel

1. Push proyek ke GitHub (pastikan `.env` tidak ikut: `git status` tidak boleh menampilkannya).
2. Di vercel.com: **Add New > Project**, pilih repository-mu. Framework Flask terdeteksi otomatis karena `requirements.txt` dan `app.py`.
3. Sebelum klik Deploy, buka **Environment Variables** dan isi:

| Key | Nilai |
|---|---|
| `SECRET_KEY` | kunci acak baru (`python -c "import secrets; print(secrets.token_hex(32))"`) |
| `JWT_SECRET_KEY` | kunci acak lain |
| `ADMIN_PASSWORD` | password admin untuk server (minimal 8 karakter) |
| `MEMBER_PASSWORD` | password member untuk server |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | dari panel filess.io |
| `SESSION_COOKIE_SECURE` | `1` |

   Jangan isi `FLASK_DEBUG`. Kunci acak untuk Vercel sebaiknya berbeda dari yang di `.env` lokal.
4. Klik **Deploy**. Hasilnya alamat `https://nama-proyek.vercel.app`.
5. Setiap perubahan variabel butuh **Redeploy** agar berlaku.

### Cek setelah tayang
- Buka `https://alamatmu.vercel.app/static/css/hanhan.css`: harus menampilkan isi CSS. Kalau 404, tampilan halaman akan polos
  (lihat bagian masalah umum di bawah).
- Login admin, tambah matakuliah, lalu refresh: data harus tetap ada (tersimpan di filess.io).
- Login member, buka `/admin`: harus 403.
- Coba API dengan `curl` (contoh di bagian 5).

## 4. Masalah umum

| Gejala | Penyebab dan solusi |
|---|---|
| Halaman 503 "Database sedang tidak dapat diakses" | Variabel `DB_*` salah, database belum dibuat, atau `init_db.py` belum dijalankan ke database itu. Cek log di Vercel (tab Logs) |
| `Access denied for user` | Username atau password database salah. Salin ulang dari panel filess.io |
| `Can't connect to MySQL server` / timeout | Host atau port salah, atau jaringan memblokir port. Coba hotspot HP |
| `max_user_connections` / terlalu banyak koneksi | Batas koneksi filess.io gratis (5). Tunggu beberapa detik lalu refresh |
| Tampilan polos tanpa CSS di Vercel | Buka `/static/css/hanhan.css`. Bila 404, pastikan folder `public/static` ikut ter-push ke GitHub |
| `Environment variable ... belum diisi` | Ada variabel yang belum diisi di Vercel. Isi lalu Redeploy |
| Login selalu gagal di lokal dengan error 400 | `SESSION_COOKIE_SECURE` harus `0` di `.env` lokal (hanya `1` di Vercel) |
| Login admin gagal di Vercel | `ADMIN_PASSWORD` di Vercel adalah password server, bukan password `.env` lokal |

## 5. API dengan token JWT

```
curl -X POST https://ALAMATMU/api/login -H "Content-Type: application/json" -d "{\"username\":\"member\",\"password\":\"PASSWORD_MEMBER\"}"
curl https://ALAMATMU/api/profil -H "Authorization: Bearer TOKEN"
curl https://ALAMATMU/api/matakuliah -H "Authorization: Bearer TOKEN"
curl https://ALAMATMU/api/pesan -H "Authorization: Bearer TOKEN"     # hanya token admin
```

## 6. Hak akses

| Alamat | Siapa yang boleh |
|---|---|
| `/`, `/pencapaian`, `/kontak`, `/login` | Semua orang |
| `/akun` | Sudah login |
| `/pesan-saya` | Hanya member |
| `/admin/...` | Hanya admin |

## 7. Struktur

```
profil_flask/
├── app.py            route, login, API JWT, akses database
├── config.py         konfigurasi (environment variable) dan koneksi database
├── extensions.py     objek db (SQLAlchemy)
├── models.py         tabel matakuliah dan pesan
├── init_db.py        membuat tabel dan data awal
├── schema.sql        alternatif init_db.py (impor lewat HeidiSQL)
├── users.py, auth.py, forms.py, data.py, buat_env.py
├── .env.example, .vercelignore, .python-version, requirements.txt
├── templates/
└── public/static/    css, js, img (dilayani CDN Vercel)
```

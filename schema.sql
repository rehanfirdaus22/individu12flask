-- schema.sql
-- Alternatif init_db.py: impor file ini lewat HeidiSQL/phpMyAdmin ke database kosong (Laragon atau filess.io).
-- Pilih database yang benar lebih dulu, lalu jalankan seluruh isi file ini.

CREATE TABLE matakuliah (
	id INTEGER NOT NULL AUTO_INCREMENT, 
	nama VARCHAR(100) NOT NULL, 
	semester INTEGER NOT NULL, 
	nilai VARCHAR(2) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT uq_matakuliah_nama_semester UNIQUE (nama, semester)
);

CREATE TABLE pesan (
	id INTEGER NOT NULL AUTO_INCREMENT, 
	waktu DATETIME NOT NULL, 
	username VARCHAR(50), 
	nama VARCHAR(50) NOT NULL, 
	email VARCHAR(120) NOT NULL, 
	telepon VARCHAR(20) NOT NULL, 
	subjek VARCHAR(30) NOT NULL, 
	pesan TEXT NOT NULL, 
	PRIMARY KEY (id)
);
CREATE INDEX ix_pesan_username ON pesan (username);

-- Data awal matakuliah
INSERT INTO matakuliah (id, nama, semester, nilai) VALUES
    (1, 'ALJABAR LINIER', 1, 'AB'),
    (2, 'BAHASA INGGRIS', 1, 'A'),
    (3, 'DASAR PEMROGRAMAN', 1, 'AB'),
    (4, 'ETIKA PENGEMBANGAN TEKNOLOGI SIBER', 1, 'A'),
    (5, 'KALKULUS', 1, 'A'),
    (6, 'KONSEP DAN FONDASI SISTEM INFORMASI', 1, 'AB'),
    (7, 'MATEMATIKA DISKRIT', 1, 'AB'),
    (8, 'SISTEM OPERASI', 1, 'B'),
    (9, 'ALGORITMA DAN STRUKTUR DATA', 2, 'AB'),
    (10, 'ARSITEKTUR DAN ORGANISASI KOMPUTER', 2, 'AB'),
    (11, 'INTERAKSI MANUSIA KOMPUTER', 2, 'AB'),
    (12, 'PEMROGRAMAN BERORIENTASI OBJEK', 2, 'A'),
    (13, 'SISTEM BASIS DATA', 2, 'AB'),
    (14, 'STATISTIKA DAN PROBABILITAS', 2, 'B'),
    (15, 'TEKNOLOGI INFORMASI DAN APLIKASI BISNIS BERKEMBANG', 2, 'AB');

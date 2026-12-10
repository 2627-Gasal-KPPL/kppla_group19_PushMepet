# Project Plan: PlotION

> Aplikasi CLI untuk menghimpun data liputan berita ITS Online: judul liputan, reporter, redaktur, tanggal liputan, dan deadline publish, serta mengingatkan kru yang melewati deadline.

---

## Aplikasi

**PlotION** adalah aplikasi berbasis terminal (CLI) untuk mencatat dan memantau penugasan liputan. Koordinator liputan mencatat liputan beserta reporter dan redakturnya, kru memperbarui status, dan aplikasi menampilkan liputan yang melewati deadline. Untuk liputan yang terlambat, aplikasi membuat pesan pengingat untuk kru terkait berdasarkan nomor telepon yang tersimpan. Saat dibuka, pengguna memilih kode kru, dan role-nya (koordinator, redaktur, atau reporter) menentukan fitur yang boleh dipakai. Semua data tersimpan di file JSON.

| Item | Keterangan |
|------|------------|
| Bahasa | Python |
| Penyimpanan | File JSON |
| Platform | Windows, Linux, dan macOS |
| Antarmuka | Perintah teks di terminal dengan prompt `plot>` |
| Data contoh | Nama kru, kode kru, dan nomor telepon yang dipakai untuk demo dan pengujian adalah data dummy |

---

## Problem dan Users

**Problem:** Penugasan liputan dicatat di spreadsheet bersama. Spreadsheet tidak mencegah data yang salah: penulisan nilai yang sama bisa berbeda-beda, dan banyak baris punya status atau tanggal yang kosong. Koordinator harus memeriksa semua baris satu per satu untuk menemukan liputan yang lewat deadline, lalu menghubungi kru satu per satu untuk mengingatkan.

**Users:** Koordinator liputan, reporter, dan redaktur yang bekerja lewat laptop. Karena dipakai secara lokal di terminal, pengguna memilih kode kru tanpa password.

**Solusi:** Data liputan, reporter, dan redaktur dihimpun di satu tempat dengan input yang divalidasi. Liputan yang lewat deadline ditampilkan otomatis, dan aplikasi menyiapkan pesan pengingat untuk kru yang bersangkutan.

---

## Metode SDLC

**Agile (iteratif), 2 sprint.**

Alasannya:
- Fiturnya bertingkat: pencatatan data dulu, lalu pemantauan deadline dan pengingat.
- Setiap sprint mengulang Requirements, Design, Code, Test untuk beberapa fitur, dan dokumen diperbarui di sprint yang sama.
- Ada waktu tersisa di akhir untuk memperbaiki bug dari hasil test.

```
Plan -> Requirements -> Use Case -> Sprint 1 (Design, Code, Test) -> Sprint 2 (Design, Code, Test) -> Submit
```

| Sprint | Fitur |
|--------|-------|
| 1 | Tambah dan lihat kru, pilih kode kru dan role, tambah dan lihat liputan, simpan dan muat JSON |
| 2 | Ubah status, hapus, cari, deadline lewat, pengingat, pembatasan hak akses per role |

---

## Anggota dan Tugas

| Anggota | NRP | Tugas utama |
|---------|-----|-------------|
| Asher Yedijah Hoesono | 5025251106 | Plan, requirements, code (liputan, status, deadline, pengingat, hak akses), testing |
| Nabil Khairie | 5025251066 | Use case, design, code (kru, pilih role, penyimpanan, daftar, cari, hapus), testing |

---

## Jadwal (5 Hari)

| Hari | Tanggal | Tahap | Output |
|:----:|---------|-------|--------|
| 1 | Kamis, 10 Des | Plan, Requirements, Use Case | `docs/01_plan.md`, `docs/02_requirements.md`, `docs/03_use_case/` |
| 2 | Jumat, 11 Des | Sprint 1: Design, Code, Test | `docs/04_design.md`, `src/` (kru, liputan, penyimpanan) |
| 3 | Sabtu, 12 Des | Sprint 2: Design, Code, Test | `src/` (ubah status, hapus, cari, deadline, pengingat), `docs/05_testing.md` (Run 1) |
| 4 | Minggu, 13 Des | Perbaikan bug, test Run 2, README, slide | `docs/05_testing.md` (final), `README.md`, `docs/slides.pdf` |
| 5 | Senin, 14 Des | Pemeriksaan akhir dan pengumpulan | Semua file ada di repository |

---

## Keterkaitan Antar Tahap

Setiap tahap memakai ID yang sama agar mudah ditelusuri.

| Tahap | Penanda |
|-------|---------|
| Requirements | `R1` dan seterusnya |
| Use Case | `UC1` dan seterusnya, masing-masing mencantumkan R-nya |
| Design | Tabel struktur kode yang menunjuk fungsi ke R |
| Test | `T1` dan seterusnya, masing-masing mencantumkan R yang diuji |

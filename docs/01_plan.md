# Project Plan: PlotION

> Aplikasi CLI untuk menghimpun data liputan berita ITS Online: judul liputan, reporter, redaktur, tanggal liputan, dan deadline publish, serta mengingatkan kru yang melewati deadline.

---

## Aplikasi

**PlotION** adalah aplikasi berbasis terminal (CLI) untuk mencatat dan memantau penugasan liputan. Koordinator liputan mencatat kru dan liputan, termasuk reporter dan redaktur yang ditugaskan. Reporter memperbarui status penulisan, redaktur memperbarui status penyuntingan, dan koordinator memantau liputan yang melewati deadline. Untuk liputan yang terlambat, aplikasi menampilkan pesan pengingat beserta nomor telepon kru terkait. Saat dibuka, pengguna memilih kode kru, dan role-nya (koordinator, reporter, atau redaktur) menentukan fitur yang boleh dipakai. Semua data tersimpan di file JSON.

| Item | Keterangan |
|------|------------|
| Bahasa | Python |
| Penyimpanan | File JSON |
| Platform | Windows, Linux, dan macOS |
| Antarmuka | Perintah teks di terminal dengan prompt `plot>` |
| Batasan | PlotION adalah aplikasi CLI lokal dengan satu sumber data JSON. Aplikasi tidak mendukung sinkronisasi data antarperangkat secara otomatis |
| Data contoh | Nama kru, kode kru, dan nomor telepon yang dipakai untuk demo dan pengujian adalah data dummy |

---

## Problem dan Users

**Problem:** Penugasan liputan dicatat di spreadsheet bersama. Spreadsheet tidak mencegah data yang salah: penulisan nilai yang sama bisa berbeda-beda, dan banyak baris punya status atau tanggal yang kosong. Koordinator harus memeriksa semua baris satu per satu untuk menemukan liputan yang lewat deadline, lalu menghubungi kru satu per satu untuk mengingatkan.

**Users:** Pengguna bekerja lewat laptop. Karena dipakai secara lokal di terminal, pengguna memilih kode kru tanpa password. Semua pengguna adalah Kru dengan salah satu role berikut:

| Role | Tanggung jawab |
|------|----------------|
| Koordinator | Mengelola kru dan liputan, menugaskan reporter dan redaktur, serta memantau deadline |
| Reporter | Menulis liputan yang ditugaskan kepadanya dan memperbarui status penulisan |
| Redaktur | Menyunting liputan yang ditugaskan kepadanya dan memperbarui status penyuntingan |

**Solusi:** Data liputan, reporter, dan redaktur dihimpun di satu tempat dengan input yang divalidasi. Liputan yang lewat deadline ditampilkan, dan aplikasi menyiapkan pesan pengingat untuk kru yang bersangkutan.

---

## Metode SDLC

**Agile (iteratif), 2 sprint.**

Alasannya:
- Fiturnya bertingkat: pencatatan kru dan liputan dulu, lalu pembaruan status, pemantauan deadline, dan pengingat.
- Setiap sprint mengulang Requirements, Use Case, Design, Code, dan Test untuk fitur sprint tersebut, dan dokumen diperbarui di sprint yang sama.
- Ada waktu tersisa di akhir untuk memperbaiki bug dari hasil test.

Requirements dan use case seluruh fitur dibuat garis besarnya di awal. Pada setiap sprint, bagian untuk fitur sprint itu ditinjau dan diperbarui sebelum Design, Code, dan Test.

```
Plan -> Sprint 1 (Requirements, Use Case, Design, Code, Test) -> Sprint 2 (Requirements, Use Case, Design, Code, Test) -> Perbaikan dan Submit
```

| Sprint | Use case | Requirement | Fitur |
|--------|----------|-------------|-------|
| 1 | UC01, UC02, UC05, UC06, UC07 | R1 sampai R6, R13 | Pilih kode kru dan role, pembatasan hak akses per role, tambah dan lihat kru, tambah liputan beserta reporter dan redakturnya, lihat liputan sesuai role, simpan dan muat JSON |
| 2 | UC02.01, UC03, UC04, UC08, UC09, UC10 | R7 sampai R12 | Cari liputan, ubah status oleh reporter dan redaktur, hapus liputan, liputan lewat deadline, pengingat |

Pembatasan hak akses (R2) ada di Sprint 1 karena pengelolaan kru dan liputan sudah hanya boleh dilakukan koordinator. Fitur Sprint 2 memakai pembatasan yang sama.

---

## Anggota dan Tugas

Kedua anggota mengerjakan dokumentasi, implementasi, dan pengujian.

| Anggota | NRP | Dokumentasi | Implementasi | Pengujian |
|---------|-----|-------------|--------------|-----------|
| Asher Yedijah Hoesono | 5025251106 | `01_plan.md`, `02_requirements.md`, `README.md` | UC07, UC03, UC04, UC09, UC10, pembatasan hak akses (R2) | Test case R2, R5, R7, R8, R11, R12 |
| Nabil Khairie | 5025251066 | `03_use_case/`, `04_design.md`, `slides.pdf` | UC01, UC02, UC02.01, UC05, UC06, UC08, penyimpanan JSON (R13) | Test case R1, R3, R4, R6, R9, R10, R13 |

Kedua anggota menulis bagian masing-masing di `05_testing.md`, lalu menjalankan semua test case bersama pada Run 2.

---

## Jadwal (5 Hari)

| Hari | Tanggal | Tahap | Output |
|:----:|---------|-------|--------|
| 1 | Kamis, 10 Des | Plan dan draf Requirements | `docs/01_plan.md`, `docs/02_requirements.md` |
| 2 | Jumat, 11 Des | Draf Use Case | `docs/03_use_case/` |
| 3 | Sabtu, 12 Des | Finalisasi dokumen 01 sampai 03. Sprint 1: Design, Code, Test | `docs/04_design.md` (fitur Sprint 1), `src/` (UC01, UC02, UC05, UC06, UC07, hak akses, penyimpanan), `docs/05_testing.md` (Run 1 Sprint 1) |
| 4 | Minggu, 13 Des | Sprint 2: Review Requirements dan Use Case, Design, Code, Test. Draf slide | `docs/04_design.md` (lengkap), `src/` (UC02.01, UC03, UC04, UC08, UC09, UC10), `docs/05_testing.md` (Run 1 Sprint 2), `docs/slides.pdf` |
| 5 | Senin, 14 Des | Perbaikan bug, test Run 2, README, pemeriksaan akhir | `docs/05_testing.md` (final), `README.md`, semua file ada di repository |

---

## Keterkaitan Antar Tahap

Setiap tahap memakai ID yang sama agar mudah ditelusuri.

| Tahap | Penanda |
|-------|---------|
| Requirements | `R1` sampai `R13` |
| Use Case | `UC01` dan seterusnya (termasuk `UC02.01`), masing-masing mencantumkan R-nya |
| Design | Tabel struktur kode yang menunjuk fungsi ke R |
| Test | `T1` dan seterusnya, masing-masing mencantumkan R yang diuji |

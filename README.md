# PlotION (Plotingan ITS Online)

PlotION adalah aplikasi terminal (CLI) untuk mencatat dan memantau penugasan liputan kru ITS Online. Koordinator mencatat kru dan liputan, reporter dan redaktur memperbarui status liputannya, dan koordinator melihat liputan yang lewat deadline beserta pesan pengingat untuk kru terkait. Data tersimpan di file JSON.

Proyek ini dikerjakan untuk mata kuliah Konsep Pengembangan Perangkat Lunak (KPPL), kelompok 19.

## Anggota

| Nama                  | NRP        |
| --------------------- | ---------- |
| Asher Yedijah Hoesono | 5025251106 |
| Nabil Khairie         | 5025251066 |

## Kebutuhan

- Python 3.9 atau lebih baru
- Windows, Linux, atau macOS
- Tidak ada library tambahan. Aplikasi hanya memakai library standar Python

## Cara Menjalankan

Jalankan dari folder utama repository:

```
python src/plotion.py
```

Saat dibuka, aplikasi meminta kode kru. Jika belum ada data tersimpan, aplikasi membuat file `data/plotion.json` dengan satu koordinator bawaan:

| Kode kru | Nama               | Role        |
| -------- | ------------------ | ----------- |
| `K01`    | Koordinator Contoh | koordinator |

Masuklah dengan `K01`, lalu tambahkan kru lain dengan `add-crew`. Kode kru tidak memakai password, sehingga bukan mekanisme autentikasi yang aman.

## Perintah

Setelah masuk, ketik perintah di prompt `plot>`. Ketik `help` untuk melihat perintah yang boleh dipakai role Anda.

| Perintah                  | Fungsi                                                                                                                    | Role               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| `list`                    | Menampilkan daftar liputan, lalu menawarkan pencarian berdasarkan judul (Enter untuk melewati)                            | Semua              |
| `status <nomor> <status>` | Mengubah status liputan miliknya. Contoh: `status 1 writing`                                                              | Reporter, redaktur |
| `crew`                    | Menampilkan daftar kru                                                                                                    | Koordinator        |
| `add-crew`                | Menambah kru (kode, nama, role, telepon)                                                                                  | Koordinator        |
| `add-story`               | Menambah liputan (judul, tanggal, deadline, reporter, redaktur)                                                           | Koordinator        |
| `delete <nomor>`          | Menghapus liputan setelah konfirmasi `y`                                                                                  | Koordinator        |
| `late`                    | Menampilkan liputan yang lewat deadline                                                                                   | Koordinator        |
| `remind`                  | Menampilkan pesan pengingat beserta nomor telepon kru liputan yang lewat deadline. Pesan hanya ditampilkan, tidak dikirim | Koordinator        |
| `help`                    | Menampilkan perintah yang boleh dipakai                                                                                   | Semua              |
| `exit`                    | Menutup aplikasi                                                                                                          | Semua              |

Tanggal ditulis dengan format `YYYY-MM-DD`.

## Contoh Penggunaan

Keluaran di bawah diambil dari aplikasi yang dijalankan dengan data dummy. Teks setelah titik dua atau setelah `plot>` adalah yang diketik pengguna.

### Koordinator menambah kru dan liputan, lalu memantau deadline

```
Kode kru: K01
Masuk sebagai Koordinator Contoh (koordinator)
Perintah yang dapat dipakai:
  list            Menampilkan daftar liputan
  crew            Menampilkan daftar kru
  add-crew        Menambah kru baru
  add-story       Menambah liputan beserta reporter dan redakturnya
  delete <nomor>  Menghapus liputan setelah konfirmasi
  late            Menampilkan liputan yang lewat deadline
  remind          Menampilkan pesan pengingat untuk liputan yang lewat deadline
  help            Menampilkan perintah yang boleh dipakai
  exit            Menutup aplikasi
plot> add-crew
Kode kru: R01
Nama: Rani Reporter
Role (koordinator/reporter/redaktur): reporter
Telepon: 0811
Kru ditambahkan: R01 - Rani Reporter (reporter)
plot> add-crew
Kode kru: E01
Nama: Eko Redaktur
Role (koordinator/reporter/redaktur): redaktur
Telepon: 0813
Kru ditambahkan: E01 - Eko Redaktur (redaktur)
plot> add-story
Judul: Liputan Wisuda ITS
Tanggal liputan (YYYY-MM-DD): 2026-12-01
Deadline publish (YYYY-MM-DD): 2026-12-05
Kode reporter: R01
Kode redaktur: E01
Liputan 1 ditambahkan: Liputan Wisuda ITS (Assigned)
plot> late
No  Judul               Tanggal     Deadline    Reporter             Redaktur            Status
--  ------------------  ----------  ----------  -------------------  ------------------  --------
1   Liputan Wisuda ITS  2026-12-01  2026-12-05  Rani Reporter (R01)  Eko Redaktur (E01)  Assigned
plot> remind
Untuk Rani Reporter (0811): Liputan "Liputan Wisuda ITS" melewati deadline publish 2026-12-05. Status saat ini: Assigned.
Untuk Eko Redaktur (0813): Liputan "Liputan Wisuda ITS" melewati deadline publish 2026-12-05. Status saat ini: Assigned.
plot> exit
Sampai jumpa
```

### Reporter mengubah status liputannya

```
Kode kru: R01
Masuk sebagai Rani Reporter (reporter)
Perintah yang dapat dipakai:
  list                     Menampilkan daftar liputan
  status <nomor> <status>  Mengubah status liputan miliknya
  help                     Menampilkan perintah yang boleh dipakai
  exit                     Menutup aplikasi
plot> list
No  Judul               Tanggal     Deadline    Reporter             Redaktur            Status
--  ------------------  ----------  ----------  -------------------  ------------------  --------
1   Liputan Wisuda ITS  2026-12-01  2026-12-05  Rani Reporter (R01)  Eko Redaktur (E01)  Assigned
Cari judul (Enter untuk lewati):
plot> status 1 writing
Status liputan 1 menjadi Writing
plot> status 1 published
Perpindahan status tidak diizinkan. Status yang boleh: Editing
plot> exit
Sampai jumpa
```

## Aturan Status

- Status liputan: `Assigned`, `Writing`, `Editing`, `Published`.
- Reporter mengubah status dari Assigned ke Writing, lalu dari Writing ke Editing.
- Redaktur mengubah status dari Editing ke Published.
- Published adalah status akhir dan tidak dapat diubah lagi.
- Koordinator tidak dapat mengubah status.
- Reporter dan redaktur hanya dapat melihat dan mengubah liputan yang ditugaskan kepadanya.
- Liputan dianggap terlambat jika deadline publish lebih awal daripada hari ini dan statusnya belum Published.

## Data

Data kru dan liputan disimpan ke `data/plotion.json` setiap ada perubahan dan dimuat kembali saat aplikasi dibuka. Folder `data/` tidak ikut di repository. Hapus file `data/plotion.json` untuk memulai dari data kosong. Semua nama dan nomor telepon di dokumentasi dan pengujian adalah data dummy.

## Struktur Repository

```
README.md
docs/
  01_plan.md            Rencana proyek
  02_requirements.md    Requirements R1 sampai R13
  03_use_case/          Diagram use case dan deskripsi use case
  04_design.md          Desain Sprint 1 dan Sprint 2
  05_testing.md         Test case dan hasil pengujian
  slides.pdf            Slide presentasi
src/
  plotion.py            Perintah dan hak akses per role
  crew.py               Kru: pilih kode, tambah, lihat
  stories.py            Liputan: tambah, lihat, cari, status, hapus, terlambat, pengingat
  storage.py            Penyimpanan dan pemuatan JSON
```

## Dokumentasi

Dokumen mengikuti urutan tahap pengerjaan. Setiap tahap memakai ID yang sama agar mudah ditelusuri: requirement `R1` sampai `R13`, use case `UC01` dan seterusnya, serta test case `T1` dan seterusnya yang mencantumkan requirement yang diuji.

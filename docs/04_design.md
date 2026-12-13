# Design: PlotION

## Sprint 1 (R1 sampai R6 dan R13)

### Commands

Saat dibuka, aplikasi memuat data dan meminta kode kru sampai kode terdaftar. Setelah kode dikenali, aplikasi menampilkan nama, role, dan daftar command yang dapat dipakai role tersebut (sama dengan `help`), lalu menampilkan prompt `plot>`. Perintah di luar hak role ditolak dengan "Akses ditolak". Perintah dengan banyak isian (`add-crew`, `add-story`) meminta isian satu per satu dan mengulang isian yang salah.

| Command | What it does | Example | Role |
|---------|--------------|---------|------|
| `list` | Menampilkan daftar liputan sesuai role | `list` | Semua |
| `crew` | Menampilkan daftar kru | `crew` | Koordinator |
| `add-crew` | Menambah kru baru | `add-crew` | Koordinator |
| `add-story` | Menambah liputan beserta reporter dan redakturnya | `add-story` | Koordinator |
| `help` | Menampilkan perintah yang boleh dipakai role kru | `help` | Semua |
| `exit` | Menutup aplikasi | `exit` | Semua |

- `list` menampilkan nomor liputan pada setiap baris. Nomor ini dipakai untuk memilih liputan pada Sprint 2.
- Kode kru yang diketik dinormalisasi dengan `strip().upper()` pada pemilihan kode kru, `add-crew` (termasuk pengecekan duplikasi), dan penugasan reporter dan redaktur pada `add-story`. Kode disimpan dalam huruf besar.
- Sebelum meminta isian, `add-story` memeriksa bahwa minimal satu reporter dan satu redaktur sudah terdaftar. Jika belum, aplikasi menampilkan "Reporter atau redaktur belum terdaftar. Tambahkan kru dengan add-crew" dan kembali ke prompt `plot>`.
- Tanggal memakai format `YYYY-MM-DD` dan divalidasi dengan modul `datetime` sebagai tanggal kalender. Tanggal yang tidak ada di kalender (misalnya `2026-02-30`) ditolak dengan "Tanggal tidak valid. Gunakan format YYYY-MM-DD". Deadline publish tidak boleh lebih awal daripada tanggal liputan.
- Role ditulis huruf kecil.
- Pesan tambahan di luar `use_cases.md`: "Perintah tidak dikenal. Ketik help".

### Data Storage

Semua data disimpan dalam satu file `data/plotion.json` di root project (folder yang berisi `src/` dan `docs/`). Lokasinya dihitung dari lokasi `src/storage.py`, sehingga tidak bergantung pada folder tempat aplikasi dijalankan. Folder `data/` dibuat jika belum ada.

```json
{
  "next_nomor_liputan": 2,
  "kru": [
    {"kode": "K01", "nama": "Koordinator Contoh", "role": "koordinator", "telepon": "081200000001"},
    {"kode": "R01", "nama": "Reporter Contoh", "role": "reporter", "telepon": "081200000002"},
    {"kode": "E01", "nama": "Redaktur Contoh", "role": "redaktur", "telepon": "081200000003"}
  ],
  "liputan": [
    {
      "nomor": 1,
      "judul": "Contoh Liputan",
      "reporter": "R01",
      "redaktur": "E01",
      "tanggal_liputan": "2026-12-10",
      "deadline_publish": "2026-12-12",
      "status": "Assigned"
    }
  ]
}
```

Liputan menyimpan kode kru, sedangkan nama dan nomor telepon diambil dari data `kru`. Liputan baru selalu berstatus `Assigned`. Semua data contoh adalah data dummy.

`next_nomor_liputan` adalah nomor untuk liputan berikutnya. `add_story()` memakainya sebagai `nomor`, lalu menaikkannya satu dan menyimpannya. Penghitung hanya bertambah, sehingga nomor liputan unik dan tidak dipakai ulang.

Penanganan file saat aplikasi dibuka:
- Belum ada: membuat data awal (satu koordinator bawaan `K01`, `next_nomor_liputan` bernilai 1, liputan kosong) dan menyimpannya.
- Kosong: membuat data awal dengan pemberitahuan "File data kosong. Data awal dibuat dengan satu koordinator bawaan".
- Valid (JSON benar dan strukturnya sesuai, lihat di bawah): memuat data.
- Rusak (bukan JSON valid, atau strukturnya tidak sesuai): menampilkan "File data rusak atau bukan JSON yang valid. Perbaiki atau pindahkan file, lalu jalankan ulang", lalu berhenti tanpa menimpa file.
- Gagal menyimpan data awal (file belum ada atau kosong): menampilkan "Gagal menyimpan data awal. Aplikasi dihentikan", lalu menghentikan aplikasi.

Struktur yang valid:
- Data berupa object dengan field `next_nomor_liputan`, `kru`, dan `liputan`.
- `next_nomor_liputan` adalah bilangan bulat (bukan boolean) minimal 1 dan lebih besar dari semua `nomor` liputan.
- Setiap kru adalah object dengan `kode`, `nama`, `role`, dan `telepon` bertipe string. `role` adalah `koordinator`, `reporter`, atau `redaktur`.
- Setiap liputan adalah object dengan `nomor` (bilangan bulat), `judul`, `reporter`, `redaktur`, `tanggal_liputan`, `deadline_publish`, dan `status` (string). Kedua tanggal adalah tanggal kalender valid, dan `status` adalah `Assigned`, `Writing`, `Editing`, atau `Published`.

Penanganan saat menyimpan:
- `save_data()` menulis ke file sementara `data/plotion.json.tmp`, lalu menggantikan file asli.
- Jika gagal, aplikasi menampilkan "Gagal menyimpan data. Perubahan tidak tersimpan", tidak menampilkan pesan berhasil, dan memulihkan data di memori seperti sebelum perintah.

### Code Structure

Kode berada di folder `src/`.

| File | Function | Job | Req |
|------|----------|-----|-----|
| `plotion.py` | `main()` | Memuat data, meminta kode kru, menampilkan nama, role, dan command sesuai role, lalu menjalankan loop prompt `plot>` sampai `exit` | R1, R2, R13 |
| `plotion.py` | `is_allowed()` | Memeriksa apakah role boleh memakai perintah | R2 |
| `plotion.py` | `run_command()` | Membaca perintah, memeriksa hak akses, lalu memanggil fungsi fitur | R2 |
| `crew.py` | `choose_crew_code()` | Meminta kode kru, menormalisasinya dengan `strip().upper()`, sampai valid, lalu menentukan role | R1 |
| `crew.py` | `add_crew()` | Menambah kru baru. Kode dinormalisasi dengan `strip().upper()` sebelum pengecekan duplikasi | R3 |
| `crew.py` | `list_crew()` | Menampilkan daftar kru | R4 |
| `stories.py` | `add_story()` | Menambah liputan beserta reporter dan redaktur. Lebih dulu memeriksa bahwa minimal satu reporter dan satu redaktur terdaftar. Memvalidasi isian, tanggal kalender dengan `datetime`, deadline tidak lebih awal daripada tanggal liputan, dan role kode reporter dan redaktur (dinormalisasi dengan `strip().upper()`), lalu memakai dan menaikkan `next_nomor_liputan` | R5 |
| `stories.py` | `visible_stories()` | Memilih liputan yang boleh dilihat sesuai role | R6 |
| `stories.py` | `list_stories()` | Menampilkan daftar liputan beserta nomor liputan | R6 |
| `storage.py` | `default_data()` | Membuat data awal dengan satu koordinator bawaan | R13 |
| `storage.py` | `load_data()` | Memuat file JSON sesuai aturan penanganan file, termasuk memeriksa tipe data dan field yang diperlukan, dan tidak menimpa file yang tidak valid | R13 |
| `storage.py` | `save_data()` | Menyimpan data ke file JSON dan melaporkan berhasil atau gagal | R13 |

## Sprint 2 (R7 sampai R12)

### Commands

Sprint 2 menambah empat command dan pencarian pada `list`. Command Sprint 1 tidak berubah. Command yang memerlukan nomor liputan ditulis dalam satu baris bersama argumennya (misalnya `status 2 writing`). Jika argumen kurang, aplikasi menampilkan format perintah yang benar, misalnya "Format: status <nomor> <status>".

| Command | What it does | Example | Role |
|---------|--------------|---------|------|
| `list` | Menampilkan daftar liputan sesuai role, lalu menawarkan pencarian judul yang dapat dilewati dengan Enter | `list` | Semua |
| `status <number> <status>` | Mengubah status liputan miliknya. Reporter: `Writing` atau `Editing`. Redaktur: `Published` | `status 2 writing` | Reporter, Redaktur |
| `delete <number>` | Menghapus liputan setelah konfirmasi | `delete 3` | Koordinator |
| `late` | Menampilkan liputan yang lewat deadline | `late` | Koordinator |
| `remind` | Menampilkan pesan pengingat untuk reporter dan redaktur dari liputan yang lewat deadline | `remind` | Koordinator |

- **Pencarian** bukan perintah terpisah. Setelah daftar tampil, aplikasi menampilkan "Cari judul (Enter untuk lewati):". Enter kosong melewati pencarian. Isian yang hanya berisi spasi ditolak dengan "Kata kunci tidak boleh kosong", lalu aplikasi meminta input kembali. Pencarian tidak membedakan huruf besar dan kecil, mencocokkan sebagian judul, dan hanya mencakup liputan yang boleh dilihat role tersebut. Jika tidak ada yang cocok, aplikasi menampilkan "Liputan tidak ditemukan". Pencarian tidak ditawarkan jika daftar kosong. Karena prompt ini, baris berikutnya setelah `list` dibaca sebagai kata kunci, bukan sebagai perintah.
- **Status** ditulis tanpa membedakan huruf besar dan kecil dan disimpan dengan huruf awal besar. Pemeriksaan berurutan: nomor berupa angka ("Nomor harus berupa angka"), liputan ada ("Liputan tidak ditemukan"), liputan milik kru ini ("Akses ditolak"), status dikenal ("Status tidak dikenal"), lalu perpindahan sesuai aturan. Perpindahan yang tidak sesuai ditolak dengan "Perpindahan status tidak diizinkan" disertai status yang boleh jika ada. Aplikasi menyimpan perubahan lalu menampilkan konfirmasi.
- **Redaktur** diperiksa berdasarkan status liputan saat ini: Assigned atau Writing ditolak dengan "Tulisan belum diserahkan reporter", dan Published ditolak dengan "Liputan sudah diterbitkan". Status Editing hanya boleh menjadi Published.
- **Delete** menampilkan "Hapus liputan <nomor> (<judul>)? (y/n):". Hanya `y` atau `Y` yang menghapus. Jawaban lain membatalkan dengan "Penghapusan dibatalkan" tanpa mengubah data. Liputan dengan status apa pun boleh dihapus.
- **Lewat deadline** berarti deadline publish lebih awal daripada tanggal hari ini dan status bukan Published. Deadline yang sama dengan hari ini belum terlambat. `late` menampilkan kolom yang sama dengan `list`, diurutkan menurut nomor. Jika tidak ada, aplikasi menampilkan "Tidak ada liputan yang lewat deadline".
- **Remind** menyusun satu pesan untuk reporter dan satu untuk redaktur pada setiap liputan yang lewat deadline, memakai aturan yang sama dengan `late`. Pesan hanya ditampilkan di terminal dan tidak dikirim. Jika tidak ada, aplikasi menampilkan "Tidak ada pengingat". Format pesan: `Untuk <nama> (<telepon>): Liputan "<judul>" melewati deadline publish <tanggal>. Status saat ini: <status>.`
- Pesan tambahan di luar `use_cases.md`: "Nomor harus berupa angka", "Status tidak dikenal", "Perpindahan status tidak diizinkan", "Penghapusan dibatalkan", dan format perintah jika argumen kurang.

### Data Storage

Struktur `data/plotion.json` dan aturan file tidak berubah. Perubahan status dan penghapusan liputan disimpan dengan `save_data()` seperti perubahan lain. Jika gagal, aplikasi menampilkan "Gagal menyimpan data. Perubahan tidak tersimpan" dan memulihkan data di memori seperti sebelum perintah.

Menghapus liputan tidak mengubah `next_nomor_liputan`, sehingga nomor yang pernah dipakai tidak dipakai ulang. File tetap valid setelah penghapusan karena `next_nomor_liputan` tetap lebih besar daripada semua `nomor` yang tersisa. Perubahan status hanya mengganti field `status` dengan salah satu dari `Assigned`, `Writing`, `Editing`, atau `Published`.

### Code Structure

Fungsi yang berubah atau ditambah pada Sprint 2:

| File | Function | Job | Req |
|------|----------|-----|-----|
| `plotion.py` | `run_command()` | Berubah: memisahkan baris perintah menjadi nama perintah dan argumen, memeriksa hak akses, lalu memanggil fungsi fitur dengan argumennya | R2 |
| `stories.py` | `list_stories()` | Berubah: setelah daftar tampil, menawarkan pencarian yang dapat dilewati dengan Enter | R6, R10 |
| `stories.py` | `search_stories()` | Mencari judul yang memuat kata kunci (tanpa membedakan huruf besar dan kecil) dari hasil `visible_stories()` | R10 |
| `stories.py` | `update_writing_status()` | Reporter mengubah status liputannya: Assigned ke Writing atau Writing ke Editing, dengan pemeriksaan berurutan seperti di atas, lalu menyimpan | R7 |
| `stories.py` | `update_editing_status()` | Redaktur mengubah status liputannya dari Editing ke Published, dengan pesan khusus untuk status Assigned, Writing, dan Published, lalu menyimpan | R8 |
| `stories.py` | `delete_story()` | Menghapus liputan setelah konfirmasi tanpa mengubah `next_nomor_liputan`, lalu menyimpan | R9 |
| `stories.py` | `is_late()` | Menentukan apakah liputan lewat deadline: deadline sebelum tanggal yang diberikan dan status bukan Published. Tanggal hari ini diberikan sebagai parameter agar mudah diuji | R11 |
| `stories.py` | `list_late_stories()` | Menampilkan liputan yang lewat deadline | R11 |
| `stories.py` | `show_reminders()` | Menampilkan pesan pengingat beserta nomor telepon untuk reporter dan redaktur dari setiap liputan yang lewat deadline | R12 |

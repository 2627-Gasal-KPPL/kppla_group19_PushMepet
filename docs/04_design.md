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

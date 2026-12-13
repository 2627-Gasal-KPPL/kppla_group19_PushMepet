# Testing: PlotION

## Run 1 - Sprint 1 (R1 sampai R6 dan R13)

Pengujian dijalankan langsung melalui `python src/plotion.py` untuk fitur Sprint 1 (`UC01`, `UC02`, `UC05`, `UC06`, `UC07`, hak akses `R2`, dan penyimpanan `R13`). Test case dijalankan berurutan: data dari test sebelumnya dipakai oleh test berikutnya. Test yang diakhiri `Ctrl+C` tidak menyimpan perubahan apa pun.

| ID | Req | Input | Expected | Actual | Result |
| --- | --- | --- | --- | --- | --- |
| T1 | R13 | Jalankan `python src/plotion.py` saat `data/plotion.json` belum ada | Membuat `data/plotion.json` berisi koordinator bawaan `K01` dan meminta kode kru | File `data/plotion.json` terbuat dengan `K01` dan prompt `Kode kru:` tampil | Pass |
| T2 | R1 | Pada `Kode kru:` masukkan `""` (kosong), lalu `XYZ` | Menolak dengan `"Kode kru tidak boleh kosong"` dan `"Kode kru tidak ditemukan"` lalu meminta ulang | Menampilkan kedua pesan error tersebut tanpa crash dan meminta input ulang | Pass |
| T3 | R1 | Pada `Kode kru:` masukkan `k01` (huruf kecil) | Dinormalisasi ke `K01`, masuk sebagai `Koordinator Contoh (koordinator)`, tampilkan daftar perintah Koordinator | Tampil `"Masuk sebagai Koordinator Contoh (koordinator)"` beserta daftar perintah dan prompt `plot>` | Pass |
| T4 | R4 | Ketik `crew` sebagai `K01` | Menampilkan tabel daftar kru berisi `K01` | Tabel menampilkan baris `K01`, `Koordinator Contoh`, `koordinator`, `081200000001` | Pass |
| T5 | R6 | Ketik `list` saat belum ada liputan | Menampilkan `"Belum ada liputan"` | Menampilkan `"Belum ada liputan"` | Pass |
| T6 | R5 | Ketik `add-story` sebelum ada reporter dan redaktur | Menampilkan `"Reporter atau redaktur belum terdaftar. Tambahkan kru dengan add-crew"` dan kembali ke `plot>` | Pesan error tampil dan kembali ke `plot>` tanpa crash | Pass |
| T7 | - | Ketik perintah tidak dikenal `unknown-cmd` | Menampilkan `"Perintah tidak dikenal. Ketik help"` | Menampilkan `"Perintah tidak dikenal. Ketik help"` | Pass |
| T8 | R3 | Ketik `add-crew` -> kode kosong, lalu `k01` (duplikat), lalu kode `tmp`, nama `Tmp`, role `admin`, lalu `Ctrl+C` | Menolak dengan `"Isian tidak boleh kosong"`, `"Kode kru sudah dipakai"`, dan `"Role tidak valid"`, serta tidak ada kru baru tersimpan | Seluruh validasi ditolak dengan pesan yang sesuai, input diminta ulang, dan data kru tidak berubah | Pass |
| T9 | R3, R13 | Ketik `add-crew` -> tambah `r01` (`Rani Reporter`, `reporter`), `r02` (`Raka Reporter`, `reporter`), `e01` (`Eko Redaktur`, `redaktur`) | Kode disimpan huruf besar (`R01`, `R02`, `E01`), tersimpan ke `data/plotion.json`, tampil konfirmasi | Ketiga kru tersimpan dengan kode huruf besar dan pesan konfirmasi tampil | Pass |
| T10 | R5 | Ketik `add-story` -> judul kosong, tanggal `2026-02-30`, deadline `2026-12-10` (< tanggal liputan `2026-12-12`), kode reporter `e01`, kode redaktur `r01`, lalu `Ctrl+C` | Menolak masing-masing dengan `"Judul tidak boleh kosong"`, `"Tanggal tidak valid. Gunakan format YYYY-MM-DD"`, `"Deadline publish tidak boleh lebih awal daripada tanggal liputan"`, `"Reporter tidak valid"`, `"Redaktur tidak valid"` | Seluruh input salah ditolak dengan pesan tepat dan diminta ulang | Pass |
| T11 | R5 | Ketik `add-story` -> judul `Judul`, tanggal liputan `2026-1-5`, lalu `abc`, lalu `2026-12-12`, deadline `2026-12-11` (satu hari sebelum tanggal liputan), lalu `Ctrl+C` | Format tanggal selain `YYYY-MM-DD` ditolak dengan `"Tanggal tidak valid. Gunakan format YYYY-MM-DD"`. Deadline satu hari lebih awal ditolak. Tidak ada liputan tersimpan | Kedua tanggal salah ditolak dengan pesan tanggal tidak valid, deadline `2026-12-11` ditolak dengan pesan deadline, dan `data/plotion.json` tetap tanpa liputan | Pass |
| T12 | R5, R13 | Ketik `add-story` -> liputan 1 (`Liputan Wisuda ITS`, tanggal `2026-12-12`, deadline `2026-12-14`, `r01`, `e01`) dan liputan 2 (`Liputan Seminar KPPL`, tanggal `2026-12-12`, deadline `2026-12-12` sama dengan tanggal liputan, `r02`, `e01`) | Keduanya diterima (deadline sama dengan tanggal liputan diperbolehkan), tersimpan dengan nomor `1` dan `2`, status awal `Assigned`, `next_nomor_liputan` menjadi `3` | Tampil konfirmasi `Liputan 1` dan `Liputan 2` berstatus `Assigned` dan tersimpan di JSON dengan `next_nomor_liputan` `3` | Pass |
| T13 | R6 | Ketik `list` sebagai Koordinator (`K01`) | Menampilkan semua liputan (`1` dan `2`) | Tabel menampilkan kedua liputan beserta nomor, tanggal, deadline, reporter, redaktur, dan status | Pass |
| T14 | R13 | Ketik `exit`, jalankan ulang aplikasi, lalu masuk sebagai `r01` | Data kru dan liputan tetap termuat dari `data/plotion.json` | Berhasil masuk sebagai `Rani Reporter (reporter)` dengan data sebelumnya utuh | Pass |
| T15 | R6 | Ketik `list` sebagai Reporter (`R01`) | Hanya menampilkan liputan milik `R01` (`Liputan Wisuda ITS`), tidak menampilkan liputan `R02` | Hanya `Liputan Wisuda ITS` yang tampil | Pass |
| T16 | R2 | Sebagai Reporter (`R01`), ketik `crew`, `add-crew`, `add-story`, dan `help` | Ketiga perintah Koordinator ditolak dengan `"Akses ditolak"`; `help` hanya menampilkan perintah untuk reporter | Ketiga perintah mencetak `"Akses ditolak"` dan `help` tidak menampilkan `add-crew` | Pass |
| T17 | R6 | Masuk sebagai Redaktur (`E01`), ketik `list` | Menampilkan liputan yang ditugaskan ke `E01` (liputan `1` dan `2`) | Tabel menampilkan kedua liputan milik `E01` | Pass |
| T18 | R2 | Sebagai Redaktur (`E01`), ketik `crew`, `add-crew`, dan `add-story` | Semua ditolak dengan `"Akses ditolak"` | Ketiga perintah mencetak `"Akses ditolak"` | Pass |
| T19 | R13 | Kosongkan isi `data/plotion.json` lalu jalankan aplikasi | Menampilkan `"File data kosong. Data awal dibuat dengan satu koordinator bawaan"` dan membuat `K01` | Pemberitahuan tampil dan `K01` dibuat ulang di `data/plotion.json` | Pass |
| T20 | R13 | Isi `data/plotion.json` dengan JSON rusak (`{bad json`) lalu jalankan aplikasi | Menampilkan pesan file data rusak, keluar dengan kode error `1`, dan file tidak ditimpa | Pesan error tampil, exit code `1`, isi file tetap `{bad json` | Pass |
| T21 | R13 | Isi `data/plotion.json` dengan skema tidak valid (`next_nomor_liputan <= nomor`) lalu jalankan aplikasi | Menampilkan pesan file data rusak, keluar dengan kode error `1`, dan file tidak ditimpa | Pesan error tampil, exit code `1`, isi file tidak berubah | Pass |

## Run 1 - Sprint 2 (R7 sampai R12)

Pengujian dijalankan langsung melalui `python src/plotion.py` untuk fitur Sprint 2 (`UC02.01`, `UC03`, `UC04`, `UC08`, `UC09`, `UC10`). Test case dijalankan berurutan mulai dari T22: data dari test sebelumnya dipakai oleh test berikutnya. Test yang diakhiri dengan `exit` menyimpan perubahan ke `data/plotion.json`.

Sejak Sprint 2, `list` menampilkan prompt `Cari judul (Enter untuk lewati):` setelah daftar. Test Sprint 1 yang memakai `list` dijalankan ulang pada Run 2 dengan menekan Enter pada prompt tersebut.

Persiapan sebelum T22: hapus `data/plotion.json`, jalankan aplikasi, lalu masuk sebagai `K01`. Tambahkan kru dengan `add-crew`:

| Kode | Nama | Role | Telepon |
| --- | --- | --- | --- |
| R01 | Rani Reporter | reporter | 0811 |
| R02 | Raka Reporter | reporter | 0812 |
| E01 | Eko Redaktur | redaktur | 0813 |
| E02 | Edo Redaktur | redaktur | 0814 |

Tambahkan liputan dengan `add-story`. Tanggal liputan semuanya `2000-01-01`:

| No | Judul | Deadline publish | Reporter | Redaktur |
| --- | --- | --- | --- | --- |
| 1 | Liputan Wisuda ITS | 2000-01-05 | R01 | E01 |
| 2 | Liputan Seminar KPPL | 2099-12-31 | R02 | E01 |
| 3 | Rapat Redaksi | tanggal hari ini | R01 | E01 |
| 4 | Berita Kampus | 2000-01-02 | R02 | E02 |
| 5 | Berita Penyuntingan | 2000-01-03 | R02 | E02 |

Semua data adalah data dummy. Liputan 3 memakai tanggal hari ini untuk menguji batas: deadline yang sama dengan hari ini belum dianggap terlambat.

| ID | Req | Input | Expected | Actual | Result |
| --- | --- | --- | --- | --- | --- |
| T22 | R10 | Masuk sebagai `K01`, ketik `list`, lalu pada `Cari judul` masukkan `WISUDA` | Daftar semua liputan tampil, lalu hasil pencarian hanya memuat `Liputan Wisuda ITS` (huruf besar dan kecil tidak dibedakan) | Daftar lengkap tampil, lalu hasil pencarian hanya memuat `Liputan Wisuda ITS` | Pass |
| T23 | R10 | Ketik `list`, pada `Cari judul` masukkan spasi saja (`"   "`), lalu masukkan `zzz` | Spasi ditolak dengan `"Kata kunci tidak boleh kosong"` dan prompt diulang. `zzz` menampilkan `"Liputan tidak ditemukan"` | Kedua pesan tampil berurutan tanpa crash | Pass |
| T24 | R10 | Ketik `list`, lalu tekan Enter kosong pada `Cari judul` | Pencarian dilewati dan aplikasi kembali ke prompt `plot>` | Tidak ada hasil pencarian dan prompt `plot>` tampil kembali | Pass |
| T25 | R10 | Masuk sebagai `R01`, ketik `list`, lalu cari `seminar` | Menampilkan `"Liputan tidak ditemukan"` karena `Liputan Seminar KPPL` milik `R02`, di luar liputan `R01` (R6) | Menampilkan `"Liputan tidak ditemukan"` dan liputan `R02` tidak tampil | Pass |
| T26 | R7 | Masuk sebagai `R01`, ketik `status 1 writing`, lalu `status 1 EDITING` | Status berubah Assigned ke Writing, lalu ke Editing, masing-masing dengan konfirmasi dan tersimpan ke JSON. Huruf besar dan kecil pada status tidak dibedakan | Tampil `"Status liputan 1 menjadi Writing"` dan `"Status liputan 1 menjadi Editing"`, JSON menyimpan `Editing` | Pass |
| T27 | R7 | Sebagai `R01`, ketik `status 3 editing` (melompati Writing), `status 3 foo`, dan `status 1 published` (liputan 1 berstatus Editing) | Ditolak dengan `"Perpindahan status tidak diizinkan. Status yang boleh: Writing"`, `"Status tidak dikenal"`, dan `"Perpindahan status tidak diizinkan"` tanpa daftar status karena tidak ada perpindahan yang boleh | Ketiganya ditolak dengan pesan tersebut dan status liputan 3 tetap `Assigned` | Pass |
| T28 | R7 | Sebagai `R01`, ketik `status 2 writing` (milik `R02`), `status 99 writing`, `status x writing`, dan `status 3` | Ditolak dengan `"Akses ditolak"`, `"Liputan tidak ditemukan"`, `"Nomor harus berupa angka"`, dan `"Format: status <nomor> <status>"` | Keempat pesan tampil dan status liputan 2 tetap `Assigned` | Pass |
| T29 | R8 | Masuk sebagai `E01`, ketik `status 2 published` (Assigned), `status 1 writing` (Editing), dan `status 4 published` (milik `E02`) | Ditolak dengan `"Tulisan belum diserahkan reporter"`, `"Perpindahan status tidak diizinkan. Status yang boleh: Published"`, dan `"Akses ditolak"` | Ketiganya ditolak dan status liputan 1 tetap `Editing` | Pass |
| T30 | R8 | Sebagai `E01`, ketik `status 1 published` dua kali | Pertama menjadi Published dan tersimpan. Kedua ditolak dengan `"Liputan sudah diterbitkan"` karena Published adalah status akhir | Tampil `"Status liputan 1 menjadi Published"`, lalu `"Liputan sudah diterbitkan"` | Pass |
| T31 | R2, R7 | Masuk sebagai `K01`, ketik `status 3 writing` | Ditolak dengan `"Akses ditolak"` karena koordinator tidak dapat mengubah status | Menampilkan `"Akses ditolak"` dan status liputan 3 tetap `Assigned` | Pass |
| T32 | R11 | Sebagai `K01`, ketik `late` | Hanya liputan 4 dan 5 yang tampil (deadline sebelum hari ini dan belum Published). Liputan 1 (Published), 2 (deadline 2099), dan 3 (deadline hari ini) tidak tampil | Tabel hanya memuat `Berita Kampus` dan `Berita Penyuntingan` | Pass |
| T33 | R12 | Sebagai `K01`, ketik `remind` | Menampilkan empat pesan, untuk reporter dan redaktur dari liputan 4 dan 5, lengkap dengan nama, telepon, judul, deadline, dan status. Pesan hanya ditampilkan, tidak dikirim | Empat pesan tampil, misalnya `Untuk Raka Reporter (0812): Liputan "Berita Kampus" melewati deadline publish 2000-01-02. Status saat ini: Assigned.` | Pass |
| T34 | R2 | Masuk sebagai `R01`, ketik `delete 1`, `late`, dan `remind`. Ulangi sebagai `E01` | Keenam perintah ditolak dengan `"Akses ditolak"` dan tidak ada liputan yang terhapus | Enam kali `"Akses ditolak"` dan jumlah liputan tetap 5 | Pass |
| T35 | R7 | Masuk sebagai `R02`, ketik `status 4 writing`, `status 4 editing`, `status 5 writing`, dan `status 5 editing` | Empat perubahan diterima dengan konfirmasi, liputan 4 dan 5 menjadi Editing | Empat konfirmasi tampil dan kedua liputan berstatus `Editing` | Pass |
| T36 | R8 | Masuk sebagai `E02`, ketik `status 4 published` dan `status 5 published` | Kedua liputan menjadi Published dengan konfirmasi | Tampil `"Status liputan 4 menjadi Published"` dan `"Status liputan 5 menjadi Published"` | Pass |
| T37 | R11, R12 | Masuk sebagai `K01`, ketik `late`, lalu `remind` | Menampilkan `"Tidak ada liputan yang lewat deadline"` dan `"Tidak ada pengingat"` karena liputan 1, 4, dan 5 sudah Published, sedangkan liputan 2 dan 3 belum lewat deadline | Kedua pesan tampil | Pass |
| T38 | R9 | Sebagai `K01`, ketik `delete 5` lalu jawab `n`, ketik `delete 5` lalu tekan Enter kosong, kemudian `list` dan tekan Enter pada prompt pencarian | Prompt `"Hapus liputan 5 (Berita Penyuntingan)? (y/n):"` tampil. Kedua jawaban membatalkan dengan `"Penghapusan dibatalkan"` dan data tidak berubah | Pesan batal tampil dua kali dan `list` masih menampilkan 5 liputan | Pass |
| T39 | R9, R13 | Ketik `delete 5` lalu jawab `y`, kemudian `add-story` dengan judul `Liputan Baru`, tanggal liputan `2000-01-01`, deadline `2099-12-31`, reporter `r01`, redaktur `e01` | Liputan 5 (berstatus Published) terhapus dengan konfirmasi. Liputan baru bernomor 6 karena nomor 5 tidak dipakai ulang, dan `next_nomor_liputan` menjadi 7 | Tampil `"Liputan 5 dihapus"` dan `"Liputan 6 ditambahkan"`. JSON berisi nomor 1, 2, 3, 4, 6 dengan `next_nomor_liputan` 7 | Pass |
| T40 | R9 | Sebagai `K01`, ketik `delete abc`, `delete 99`, dan `delete` | Ditolak dengan `"Nomor harus berupa angka"`, `"Liputan tidak ditemukan"`, dan `"Format: delete <nomor>"`, serta data tidak berubah | Ketiga pesan tampil dan jumlah liputan tetap 5 | Pass |

## Run 2 (T1 sampai T40)

Run 2 menjalankan ulang seluruh test case Run 1 terhadap kode final di `src/`, lewat `python src/plotion.py` dengan urutan dan data yang sama. Tidak ada perubahan kode antara Run 1 dan Run 2, karena Run 1 tidak menemukan test yang gagal. Satu-satunya perubahan input: test Sprint 1 yang menampilkan daftar liputan (T13, T15, T17) ditambah Enter pada prompt `Cari judul (Enter untuk lewati):` yang muncul sejak Sprint 2. T5 tidak berubah karena prompt tersebut tidak tampil saat daftar liputan kosong. Test Sprint 2 (T22 sampai T40) sudah memuat prompt itu sejak Run 1.

| ID | Req | Input | Result |
| --- | --- | --- | --- |
| T1 | R13 | Input sama dengan Run 1 | Pass |
| T2 | R1 | Input sama dengan Run 1 | Pass |
| T3 | R1 | Input sama dengan Run 1 | Pass |
| T4 | R4 | Input sama dengan Run 1 | Pass |
| T5 | R6 | Input sama dengan Run 1 | Pass |
| T6 | R5 | Input sama dengan Run 1 | Pass |
| T7 | - | Input sama dengan Run 1 | Pass |
| T8 | R3 | Input sama dengan Run 1 | Pass |
| T9 | R3, R13 | Input sama dengan Run 1 | Pass |
| T10 | R5 | Input sama dengan Run 1 | Pass |
| T11 | R5 | Input sama dengan Run 1 | Pass |
| T12 | R5, R13 | Input sama dengan Run 1 | Pass |
| T13 | R6 | Ditambah Enter pada prompt `Cari judul` | Pass |
| T14 | R13 | Input sama dengan Run 1 | Pass |
| T15 | R6 | Ditambah Enter pada prompt `Cari judul` | Pass |
| T16 | R2 | Input sama dengan Run 1 | Pass |
| T17 | R6 | Ditambah Enter pada prompt `Cari judul` | Pass |
| T18 | R2 | Input sama dengan Run 1 | Pass |
| T19 | R13 | Input sama dengan Run 1 | Pass |
| T20 | R13 | Input sama dengan Run 1 | Pass |
| T21 | R13 | Input sama dengan Run 1 | Pass |
| T22 | R10 | Input sama dengan Run 1 | Pass |
| T23 | R10 | Input sama dengan Run 1 | Pass |
| T24 | R10 | Input sama dengan Run 1 | Pass |
| T25 | R10 | Input sama dengan Run 1 | Pass |
| T26 | R7 | Input sama dengan Run 1 | Pass |
| T27 | R7 | Input sama dengan Run 1 | Pass |
| T28 | R7 | Input sama dengan Run 1 | Pass |
| T29 | R8 | Input sama dengan Run 1 | Pass |
| T30 | R8 | Input sama dengan Run 1 | Pass |
| T31 | R2, R7 | Input sama dengan Run 1 | Pass |
| T32 | R11 | Input sama dengan Run 1 | Pass |
| T33 | R12 | Input sama dengan Run 1 | Pass |
| T34 | R2 | Input sama dengan Run 1 | Pass |
| T35 | R7 | Input sama dengan Run 1 | Pass |
| T36 | R8 | Input sama dengan Run 1 | Pass |
| T37 | R11, R12 | Input sama dengan Run 1 | Pass |
| T38 | R9 | Input sama dengan Run 1 | Pass |
| T39 | R9, R13 | Input sama dengan Run 1 | Pass |
| T40 | R9 | Input sama dengan Run 1 | Pass |

## Summary

- Run 1 - Sprint 1: 21 test case. 21 pass, 0 fail.
- Run 1 - Sprint 2: 19 test case. 19 pass, 0 fail.
- Run 2 - T1 sampai T40: 40 test case. 40 pass, 0 fail.

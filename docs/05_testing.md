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

## Summary

- Run 1 - Sprint 1: 21 test case. 21 pass, 0 fail.

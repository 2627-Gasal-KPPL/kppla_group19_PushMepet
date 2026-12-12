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
| T8 | R3 | Ketik `add-crew` -> kode kosong, lalu `k01` (duplikat), lalu kode `tmp`, nama `Tmp`, role `admin`, lalu `Ctrl+C` | Menolak dengan `"Isian tidak boleh kosong"`, `"Kode kru sudah dipakai"`, dan `"Role tidak valid"`, serta tidak ada kru baru tersimpan | Seluruh validasi ditolak dengan pesan yang sesuai, input diminta ulang, dan data kru tidak berubah | Pass |
| T9 | R3, R13 | Ketik `add-crew` -> tambah `r01` (`Rani Reporter`, `reporter`), `r02` (`Raka Reporter`, `reporter`), `e01` (`Eko Redaktur`, `redaktur`) | Kode disimpan huruf besar (`R01`, `R02`, `E01`), tersimpan ke `data/plotion.json`, tampil konfirmasi | Ketiga kru tersimpan dengan kode huruf besar dan pesan konfirmasi tampil | Pass |
| T13 | R6 | Ketik `list` sebagai Koordinator (`K01`) | Menampilkan semua liputan (`1` dan `2`) | Tabel menampilkan kedua liputan beserta nomor, tanggal, deadline, reporter, redaktur, dan status | Pass |
| T14 | R13 | Ketik `exit`, jalankan ulang aplikasi, lalu masuk sebagai `r01` | Data kru dan liputan tetap termuat dari `data/plotion.json` | Berhasil masuk sebagai `Rani Reporter (reporter)` dengan data sebelumnya utuh | Pass |
| T15 | R6 | Ketik `list` sebagai Reporter (`R01`) | Hanya menampilkan liputan milik `R01` (`Liputan Wisuda ITS`), tidak menampilkan liputan `R02` | Hanya `Liputan Wisuda ITS` yang tampil | Pass |
| T17 | R6 | Masuk sebagai Redaktur (`E01`), ketik `list` | Menampilkan liputan yang ditugaskan ke `E01` (liputan `1` dan `2`) | Tabel menampilkan kedua liputan milik `E01` | Pass |
| T19 | R13 | Kosongkan isi `data/plotion.json` lalu jalankan aplikasi | Menampilkan `"File data kosong. Data awal dibuat dengan satu koordinator bawaan"` dan membuat `K01` | Pemberitahuan tampil dan `K01` dibuat ulang di `data/plotion.json` | Pass |
| T20 | R13 | Isi `data/plotion.json` dengan JSON rusak (`{bad json`) lalu jalankan aplikasi | Menampilkan pesan file data rusak, keluar dengan kode error `1`, dan file tidak ditimpa | Pesan error tampil, exit code `1`, isi file tetap `{bad json` | Pass |
| T21 | R13 | Isi `data/plotion.json` dengan skema tidak valid (`next_nomor_liputan <= nomor`) lalu jalankan aplikasi | Menampilkan pesan file data rusak, keluar dengan kode error `1`, dan file tidak ditimpa | Pesan error tampil, exit code `1`, isi file tidak berubah | Pass |

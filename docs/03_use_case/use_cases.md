# Use Cases: PlotION

![Use case diagram PlotION](use_case_diagram.png)

## Aktor

| Aktor       | Peran                                                                                  |
| ----------- | -------------------------------------------------------------------------------------- |
| Kru         | Aktor induk. Setiap orang yang terdaftar dengan kode kru.                              |
| Koordinator | Kru yang mengelola data kru dan liputan, termasuk penugasan, serta memantau deadline.  |
| Reporter    | Kru yang meliput dan menulis berita, lalu menyerahkannya kepada redaktur.              |
| Redaktur    | Kru yang menyunting tulisan reporter dan menerbitkannya.                               |

Koordinator, Reporter, dan Redaktur adalah spesialisasi dari Kru (actor generalization). Ketiganya mewarisi use case milik Kru, yaitu UC01 dan UC02.

## Daftar Use Case

| ID      | Use Case                        | Aktor       | Requirement |
| ------- | ------------------------------- | ----------- | ----------- |
| UC01    | Memilih Kode Kru                | Kru         | R1          |
| UC02    | Melihat Daftar Liputan          | Kru         | R6          |
| UC02.01 | Mencari Liputan                 | Kru         | R10         |
| UC03    | Memperbarui Status Penulisan    | Reporter    | R7          |
| UC04    | Memperbarui Status Penyuntingan | Redaktur    | R8          |
| UC05    | Melihat Daftar Kru              | Koordinator | R4          |
| UC06    | Menambahkan Kru                 | Koordinator | R3          |
| UC07    | Menambahkan Liputan             | Koordinator | R5          |
| UC08    | Menghapus Liputan               | Koordinator | R9          |
| UC09    | Memantau Liputan Lewat Deadline | Koordinator | R11         |
| UC10    | Melihat Pengingat Deadline      | Koordinator | R12         |

UC02.01 memperluas UC02 melalui relasi `<<extend>>`. Pencarian bersifat opsional: kru dapat melihat daftar liputan tanpa mencari.

### Requirement Lintas Fitur

R2 dan R13 tidak dibuat menjadi use case sendiri karena keduanya berlaku di banyak use case.

- **R2 (pembatasan hak akses):** Pemeriksaan hak akses dilakukan setelah UC01 berhasil mengidentifikasi kru. Pada setiap use case lainnya, aplikasi memeriksa role kru sebelum menjalankan fitur. Fitur di luar hak role ditolak dengan pesan "Akses ditolak". Pembagian hak akses ada pada matriks di bawah.
- **R13 (penyimpanan data):** Aplikasi memuat file JSON saat dibuka dan menyimpannya setiap ada perubahan data, yaitu pada UC03, UC04, UC06, UC07, dan UC08. Jika file belum ada atau kosong, aplikasi mulai dengan data kosong dan membuat satu koordinator bawaan agar ada pengguna yang dapat menambah kru.

## Matriks Hak Akses

### Per use case

| Use Case                            | Koordinator       | Reporter                    | Redaktur                    |
| ----------------------------------- | ----------------- | --------------------------- | --------------------------- |
| UC01 Memilih Kode Kru               | Ya                | Ya                          | Ya                          |
| UC02 Melihat Daftar Liputan         | Ya, semua liputan | Ya, liputan miliknya        | Ya, liputan miliknya        |
| UC02.01 Mencari Liputan             | Ya, semua liputan | Ya, liputan miliknya        | Ya, liputan miliknya        |
| UC03 Memperbarui Status Penulisan   | Tidak             | Ya, liputan miliknya        | Tidak                       |
| UC04 Memperbarui Status Penyuntingan | Tidak            | Tidak                       | Ya, liputan miliknya        |
| UC05 Melihat Daftar Kru             | Ya                | Tidak                       | Tidak                       |
| UC06 Menambahkan Kru                | Ya                | Tidak                       | Tidak                       |
| UC07 Menambahkan Liputan            | Ya                | Tidak                       | Tidak                       |
| UC08 Menghapus Liputan              | Ya                | Tidak                       | Tidak                       |
| UC09 Memantau Liputan Lewat Deadline | Ya               | Tidak                       | Tidak                       |
| UC10 Melihat Pengingat Deadline     | Ya                | Tidak                       | Tidak                       |

"Liputan miliknya" berarti liputan yang ditugaskan kepada kru tersebut sebagai reporter atau redaktur.

### Per jenis akses terhadap liputan

| Jenis akses                                       | Koordinator   | Reporter                                | Redaktur                          |
| ------------------------------------------------- | ------------- | --------------------------------------- | --------------------------------- |
| Melihat                                           | Semua liputan | Liputan miliknya                        | Liputan miliknya                  |
| Mengelola (menambah beserta penugasan, menghapus) | Ya            | Tidak                                   | Tidak                             |
| Mengerjakan (mengubah status)                     | Tidak         | Assigned ke Writing, Writing ke Editing | Editing ke Published              |

### Perpindahan status

| Dari     | Ke        | Dilakukan oleh           |
| -------- | --------- | ------------------------ |
| Assigned | Writing   | Reporter yang ditugaskan |
| Writing  | Editing   | Reporter yang ditugaskan |
| Editing  | Published | Redaktur yang ditugaskan |

Perpindahan lain ditolak, termasuk melompati tahap (misalnya Assigned langsung ke Published) dan mundur ke tahap sebelumnya. Liputan baru selalu berstatus Assigned. Published adalah status akhir dan tidak dapat diubah lagi. Koordinator tidak dapat mengubah status.

## UC01: Memilih Kode Kru

- **Actor:** Kru (Koordinator, Reporter, Redaktur)
- **Tujuan:** Aplikasi mengenali kru dan role-nya sebelum fitur dipakai.
- **Requirement:** R1
- **Main steps:**
  1. Aplikasi meminta kode kru saat dibuka.
  2. Kru memasukkan kode kru.
  3. Aplikasi mencari kode tersebut pada data kru.
  4. Aplikasi menentukan role kru dari data tersebut.
  5. Aplikasi menampilkan nama dan role kru, lalu menampilkan fitur yang boleh dipakai.
- **Wrong input:**
  - Kode kosong: aplikasi menampilkan "Kode kru tidak boleh kosong" dan meminta kode lagi.
  - Kode tidak terdaftar: aplikasi menampilkan "Kode kru tidak ditemukan" dan meminta kode lagi.
- **Batasan:** Kode kru tidak memakai password. Fitur tidak dapat dipakai sebelum kode yang valid dimasukkan.

## UC02: Melihat Daftar Liputan

- **Actor:** Kru (Koordinator, Reporter, Redaktur)
- **Tujuan:** Kru mengetahui liputan yang perlu dipantau atau dikerjakan.
- **Requirement:** R6
- **Prasyarat:** UC01 sudah berhasil.
- **Main steps:**
  1. Kru meminta daftar liputan.
  2. Aplikasi memilih liputan sesuai role. Koordinator mendapat semua liputan. Reporter mendapat liputan dengan reporter yang sama dengan kode kru. Redaktur mendapat liputan dengan redaktur yang sama dengan kode kru.
  3. Aplikasi menampilkan judul, tanggal liputan, deadline publish, reporter, redaktur, dan status setiap liputan.
- **Wrong input:**
  - Tidak ada liputan yang sesuai: aplikasi menampilkan "Belum ada liputan".
- **Batasan:** Reporter dan redaktur tidak dapat melihat liputan yang bukan miliknya. Reporter melihat redaktur dari liputannya, dan redaktur melihat reporter dari liputannya.

## UC02.01: Mencari Liputan

- **Actor:** Kru (Koordinator, Reporter, Redaktur)
- **Tujuan:** Kru menemukan liputan tertentu tanpa membaca seluruh daftar.
- **Requirement:** R10
- **Prasyarat:** UC01 sudah berhasil, sehingga kru teridentifikasi. Pencarian dilakukan secara opsional ketika kru menjalankan UC02.
- **Relasi:** `<<extend>>` terhadap UC02. Pencarian adalah aktivitas opsional saat kru melihat daftar liputan. UC02 tetap lengkap tanpa pencarian.
- **Main steps:**
  1. Kru memasukkan kata kunci judul.
  2. Aplikasi mencari liputan yang judulnya memuat kata kunci, hanya di antara liputan yang boleh dilihat kru tersebut (aturan UC02).
  3. Aplikasi menampilkan hasil dengan kolom yang sama seperti UC02.
- **Wrong input:**
  - Kata kunci kosong: aplikasi menampilkan "Kata kunci tidak boleh kosong" dan meminta kata kunci lagi.
  - Tidak ada liputan yang cocok: aplikasi menampilkan "Liputan tidak ditemukan".
- **Batasan:** Pencarian tidak menampilkan liputan di luar cakupan UC02.

## UC03: Memperbarui Status Penulisan

- **Actor:** Reporter
- **Tujuan:** Reporter melaporkan bahwa ia mulai menulis atau sudah menyerahkan tulisan kepada redaktur.
- **Requirement:** R7
- **Prasyarat:** UC01 sudah berhasil sebagai reporter, dan liputan ditugaskan kepadanya.
- **Main steps:**
  1. Reporter memilih liputan dan status baru.
  2. Aplikasi memeriksa kepemilikan penugasan: liputan harus ditugaskan kepada reporter ini. Jika tidak, perubahan tidak diizinkan.
  3. Aplikasi memeriksa bahwa perpindahan status adalah Assigned ke Writing atau Writing ke Editing.
  4. Aplikasi menyimpan status baru dan menampilkan konfirmasi.
- **Wrong input:**
  - Liputan tidak ada: aplikasi menampilkan "Liputan tidak ditemukan".
  - Liputan bukan milik reporter ini: aplikasi menampilkan "Akses ditolak".
  - Perpindahan status tidak sesuai aturan: aplikasi menolak dan menampilkan status yang boleh dipilih.
- **Batasan:** Reporter hanya mengubah liputan miliknya dan tidak dapat mengubah status menjadi Published.

## UC04: Memperbarui Status Penyuntingan

- **Actor:** Redaktur
- **Tujuan:** Redaktur menandai bahwa tulisan sudah selesai disunting dan diterbitkan.
- **Requirement:** R8
- **Prasyarat:** UC01 sudah berhasil sebagai redaktur, liputan ditugaskan kepadanya, dan statusnya Editing.
- **Main steps:**
  1. Redaktur memilih liputan.
  2. Aplikasi memeriksa kepemilikan penugasan: liputan harus ditugaskan kepada redaktur ini. Jika tidak, perubahan tidak diizinkan.
  3. Aplikasi memeriksa bahwa status liputan adalah Editing.
  4. Aplikasi mengubah status menjadi Published, menyimpannya, dan menampilkan konfirmasi.
- **Wrong input:**
  - Liputan tidak ada: aplikasi menampilkan "Liputan tidak ditemukan".
  - Liputan bukan milik redaktur ini: aplikasi menampilkan "Akses ditolak".
  - Status Assigned atau Writing: aplikasi menolak dan menampilkan "Tulisan belum diserahkan reporter".
  - Status Published: aplikasi menolak dan menampilkan "Liputan sudah diterbitkan".
- **Batasan:** Redaktur hanya mengubah liputan miliknya dan tidak dapat mengubah status tahap penulisan.

## UC05: Melihat Daftar Kru

- **Actor:** Koordinator
- **Tujuan:** Koordinator mengetahui kru yang tersedia untuk penugasan dan pengingat.
- **Requirement:** R4
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator.
- **Main steps:**
  1. Koordinator meminta daftar kru.
  2. Aplikasi menampilkan kode, nama, role, dan nomor telepon semua kru.
- **Wrong input:**
  - Belum ada data kru: aplikasi menampilkan "Belum ada kru".
- **Batasan:** Hanya koordinator. Daftar kru memuat nomor telepon, sehingga reporter dan redaktur tidak dapat melihatnya.

## UC06: Menambahkan Kru

- **Actor:** Koordinator
- **Tujuan:** Koordinator mendaftarkan kru baru agar dapat dipakai pada penugasan.
- **Requirement:** R3
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator.
- **Main steps:**
  1. Koordinator memasukkan kode kru, nama, role, dan nomor telepon.
  2. Aplikasi memeriksa bahwa semua isian terisi, kode belum dipakai, dan role valid.
  3. Aplikasi menyimpan kru baru dan menampilkan konfirmasi.
- **Wrong input:**
  - Ada isian kosong: aplikasi menampilkan "Isian tidak boleh kosong" dan meminta isian tersebut lagi.
  - Kode sudah dipakai: aplikasi menampilkan "Kode kru sudah dipakai".
  - Role bukan koordinator, reporter, atau redaktur: aplikasi menampilkan "Role tidak valid".
- **Batasan:** Hanya koordinator.

## UC07: Menambahkan Liputan

- **Actor:** Koordinator
- **Tujuan:** Koordinator mencatat liputan baru beserta reporter dan redakturnya.
- **Requirement:** R5
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator, dan reporter serta redaktur yang akan ditugaskan sudah terdaftar.
- **Main steps:**
  1. Koordinator memasukkan judul, tanggal liputan, dan deadline publish.
  2. Koordinator memasukkan kode reporter yang ditugaskan.
  3. Koordinator memasukkan kode redaktur yang ditugaskan.
  4. Aplikasi memeriksa semua isian: judul terisi, format tanggal valid, deadline publish tidak lebih awal daripada tanggal liputan (asumsi A1 pada `02_requirements.md`), serta role reporter dan redaktur sesuai.
  5. Aplikasi menyimpan liputan dengan status Assigned dan menampilkan konfirmasi.
- **Wrong input:**
  - Judul kosong: aplikasi menampilkan "Judul tidak boleh kosong".
  - Format tanggal liputan atau deadline tidak valid: aplikasi menampilkan format tanggal yang benar.
  - Deadline publish lebih awal daripada tanggal liputan: aplikasi menampilkan "Deadline publish tidak boleh lebih awal daripada tanggal liputan".
  - Kode reporter tidak terdaftar atau bukan reporter: aplikasi menampilkan "Reporter tidak valid".
  - Kode redaktur tidak terdaftar atau bukan redaktur: aplikasi menampilkan "Redaktur tidak valid".
- **Batasan:** Hanya koordinator. Penugasan reporter dan redaktur dilakukan pada saat liputan ditambahkan, bukan sebagai use case terpisah.

## UC08: Menghapus Liputan

- **Actor:** Koordinator
- **Tujuan:** Koordinator menghapus liputan yang batal atau salah input.
- **Requirement:** R9
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator.
- **Main steps:**
  1. Koordinator memilih liputan yang akan dihapus.
  2. Aplikasi meminta konfirmasi.
  3. Koordinator menyetujui.
  4. Aplikasi menghapus liputan, menyimpan perubahan, dan menampilkan konfirmasi.
- **Wrong input:**
  - Liputan tidak ada: aplikasi menampilkan "Liputan tidak ditemukan".
  - Koordinator membatalkan konfirmasi: data tidak berubah.
- **Batasan:** Hanya koordinator.

## UC09: Memantau Liputan Lewat Deadline

- **Actor:** Koordinator
- **Tujuan:** Koordinator mengetahui liputan yang terlambat tanpa memeriksa semua liputan.
- **Requirement:** R11
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator.
- **Main steps:**
  1. Koordinator meminta daftar liputan yang lewat deadline.
  2. Aplikasi memilih liputan yang lewat deadline sesuai R11: deadline publish lebih awal daripada tanggal hari ini dan status belum Published.
  3. Aplikasi menampilkan liputan tersebut beserta reporter, redaktur, dan statusnya.
- **Wrong input:**
  - Tidak ada liputan yang terlambat: aplikasi menampilkan "Tidak ada liputan yang lewat deadline".
- **Batasan:** Hanya koordinator.

## UC10: Melihat Pengingat Deadline

- **Actor:** Koordinator
- **Tujuan:** Koordinator melihat pesan pengingat untuk kru yang liputannya terlambat.
- **Requirement:** R12
- **Prasyarat:** UC01 sudah berhasil sebagai koordinator.
- **Main steps:**
  1. Koordinator meminta pengingat.
  2. Aplikasi memilih liputan yang lewat deadline dengan definisi yang sama seperti UC09 (R11).
  3. Aplikasi menyusun pesan pengingat untuk reporter dan redaktur dari setiap liputan tersebut.
  4. Aplikasi menampilkan pesan beserta nomor telepon penerimanya. Aplikasi tidak mengirim pesan tersebut.
- **Wrong input:**
  - Tidak ada liputan yang terlambat: aplikasi menampilkan "Tidak ada pengingat".
- **Batasan:** Aplikasi hanya menghasilkan dan menampilkan pesan pengingat di terminal, tanpa mengirimkannya secara otomatis. Koordinator menghubungi kru sendiri berdasarkan pesan dan nomor telepon yang ditampilkan.

## Catatan Pemodelan

- Koordinator tidak mengubah status liputan. Status mencatat pekerjaan reporter dan redaktur, sehingga hanya keduanya yang dapat mengubahnya.
- Reporter dan Redaktur dipisah karena tanggung jawabnya berbeda pada alur status.
- Penugasan reporter dan redaktur menjadi bagian UC07 sesuai R5.
- UC09 dan UC10 memakai aturan lewat deadline yang sama, tetapi keduanya perintah yang berdiri sendiri. Karena itu tidak ada relasi `<<include>>` di antara keduanya.

## Asumsi dan Usulan

Asumsi yang perlu dikonfirmasi:

- A1: Deadline publish tidak boleh lebih awal daripada tanggal liputan (lihat `02_requirements.md`). Aturan ini baru dan dipakai pada UC07.

Asumsi yang dipakai agar spesifikasi lengkap, dan belum tertulis pada requirement:

- Setiap liputan memiliki nomor yang dibuat aplikasi untuk memilih liputan pada UC03, UC04, dan UC08.
- Koordinator dapat menghapus liputan dengan status apa pun.
- Teks pesan pada alur Wrong input adalah usulan dan dapat disesuaikan saat design.

Usulan yang belum disepakati dan tidak masuk requirement:

- Koordinator dapat mengoreksi status jika kru berhalangan.
- Redaktur dapat mengembalikan tulisan dari Editing ke Writing untuk revisi.
- Koordinator dapat mengganti reporter atau redaktur setelah liputan dibuat.
- Pengingat hanya ditujukan kepada kru yang sedang memegang tahap liputan.

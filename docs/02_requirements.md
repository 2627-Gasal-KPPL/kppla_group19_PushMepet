# Requirements: PlotION

## Yang Harus Dilakukan Aplikasi

| ID | Requirement |
|----|-------------|
| R1 | Aplikasi meminta kode kru saat dibuka untuk mengidentifikasi pengguna dan menentukan role-nya (koordinator, reporter, atau redaktur). Kode kru tidak memakai password, sehingga bukan mekanisme autentikasi yang aman |
| R2 | Setelah kru berhasil diidentifikasi, aplikasi hanya mengizinkan fitur sesuai role-nya dan menolak fitur di luar hak role tersebut |
| R3 | Koordinator dapat menambah kru dengan kode kru, nama, role, dan nomor telepon. Kode kru tidak boleh sama dengan kru lain |
| R4 | Koordinator dapat melihat daftar kru |
| R5 | Koordinator dapat menambah liputan dengan judul, tanggal liputan, deadline publish, serta reporter dan redaktur yang ditugaskan. Status awal liputan adalah Assigned. Deadline publish tidak boleh lebih awal daripada tanggal liputan (asumsi A1) |
| R6 | Koordinator dapat melihat semua liputan. Reporter dan redaktur hanya dapat melihat liputan yang ditugaskan kepadanya |
| R7 | Reporter dapat mengubah status liputan yang ditugaskan kepadanya dari Assigned ke Writing dan dari Writing ke Editing |
| R8 | Redaktur dapat mengubah status liputan yang ditugaskan kepadanya dari Editing ke Published |
| R9 | Koordinator dapat menghapus liputan |
| R10 | Kru dapat mencari liputan berdasarkan judul saat melihat daftar liputan. Pencarian bersifat opsional dan hanya mencakup liputan yang boleh dilihat kru tersebut (R6) |
| R11 | Koordinator dapat melihat liputan yang lewat deadline, yaitu liputan dengan deadline publish lebih awal daripada tanggal hari ini dan status belum Published |
| R12 | Koordinator dapat melihat pesan pengingat beserta nomor telepon reporter dan redaktur untuk setiap liputan yang lewat deadline (R11). Aplikasi hanya menampilkan pesan dan tidak mengirimnya |
| R13 | Aplikasi menyimpan data kru dan liputan ke file JSON setiap ada perubahan dan memuatnya kembali saat dijalankan. Jika belum ada data tersimpan, aplikasi menyediakan satu koordinator bawaan |

## Aturan Bisnis

- Status liputan adalah Assigned, Writing, Editing, dan Published.
- Reporter hanya dapat mengubah status dengan urutan Assigned, Writing, Editing.
- Redaktur hanya dapat mengubah status dari Editing ke Published.
- Published adalah status akhir. Status tersebut tidak dapat diubah lagi.
- Koordinator tidak dapat memperbarui status penulisan maupun penyuntingan.

## Asumsi yang Perlu Dikonfirmasi

| ID | Asumsi |
|----|--------|
| A1 | Deadline publish tidak boleh lebih awal daripada tanggal liputan. Aturan ini belum disepakati sebelumnya |

---
name: animasein-kontinuitas
description: Gunakan untuk meninjau tiga bagian seri Animasein sebelum atau sesudah render, menguji kontinuitas tokoh, benda, arah aksi dan teks, serta memeriksa durasi, frame dan audio MP4. Siapkan catatan revisi yang konkret.
---

## QC wajib · Animasein · v1.0.0

Buka [aturan lengkap](references/ATURAN_QC.md) setiap mulai, lanjut, pindah sesi atau revisi. Pulihkan judul, episode, versi dan bukti terbaru. Untuk ide, naskah atau sampul saja, kerjakan sebatas permintaan. Untuk produksi, verifikasi A–C sebelum render dan D–F pada kandidat yang sama. Jangan melewati syarat saat diminta cepat. Jika bukti hilang, pemeriksaan gagal atau alat tidak tersedia, tandai **TERTAHAN** pada tahap terkait, sebut ID, perbaiki sumber dan uji ulang. Draf tetap boleh diberikan dengan status jelas. Jangan mengisi bukti fiktif atau mengaku telah menonton dan mendengar tanpa pemeriksaan.

Pemeriksaan lama di modul pendamping berfungsi untuk diagnosis. Buat salinan FINAL hanya melalui `qc.py final` setelah `pra` dan `audit` berhasil. Untuk seluruh serial, verifikasi juga `qc.py seri`. Catat perubahan sumber dan ulangi pemeriksaan yang terpengaruh. Jangan memublikasikan tanpa instruksi terpisah. Gunakan alat di akar kit. Baca `MULAI.md` di akar kit untuk langkah pemulihan dan nama berkas.


# Menjaga sambungan tiga video

Buat satu catatan per shot sebelum render. Catat bagian, ID, frame awal inklusif, frame akhir eksklusif, aksi, siapa bicara, benda yang berpindah, tangan, arah mata, sumbu kamera, jam dan arah cahaya. Pertahankan satu sumber dialog. Tandai timing sementara dan timing dari suara secara terpisah.

1. Periksa gambar masuk dan keluar tiap shot berdampingan. Lacak perubahan properti dengan alasan yang terlihat. Periksa benda yang kembali muncul setelah keluar layar. Jangan munculkan buku di meja guru bila belum ada pengambilan dan penyerahan. Periksa batas bagian 1 ke 2 dan 2 ke 3 secara khusus.
2. Periksa integritas karakter. Cocokkan wajah, plester, celah gigi, letak dasi, kacamata, jumlah jari yang semestinya terlihat dan garis kontak dengan lantai. Cari tumit bergeser, benda tembus tangan, mulut karakter yang salah bergerak, perubahan arah cahaya, dan sorot mata kosong.
3. Jaga dialog di layar tepat satu baris tengah dengan garis tepi gelap tipis, kata kunci oranye #FF6A1B dan teks lain putih. Potong frasa panjang secara alami. Uji pada layar kecil. Hindari penempatan unsur penting di kanan dan bawah antarmuka. Sesuaikan waktu dengan awal kata pada rekaman bila tersedia. Tulis status jika hanya ada efek dan teks.
4. Jalankan python3 scripts/periksa.py --plan rencana.json A.mp4 B.mp4 C.mp4 dengan Python 3, ffprobe dan ffmpeg. Gunakan JSON berupa daftar tiga objek dengan kunci fps, frames dan shots. Setiap shot berbentuk [awal,akhir] atau objek dengan start dan end dalam frame. Jalankan hanya --plan untuk praproduksi atau hanya tiga berkas untuk pemeriksaan teknis. Tambahkan --deep untuk mendeteksi bingkai hitam, jeda visual dan volume. Baca temuan secara manual. Saring jeda yang memang disengaja.
5. Putar hasil aktual dan periksa frame sekitar sambungan. Ambil lembar kontak setiap detik serta gambar awal, detik 3, detik 15, tengah, akhir. Nilai gerak, keterbacaan, benda terpotong, perhatian penonton dan suara. Ukur level setelah enkode jika ada audio. Bedakan lolos pemeriksaan teknis dari persetujuan artistik. Jangan mengaku memutar atau mendengar sesuatu yang tidak diperiksa.
6. Laporkan masalah dengan ID, waktu, gejala dan tindakan. Perbaiki sumber yang dipakai bersama dan uji ulang semua bagian terdampak. Simpan versi sebelumnya dan hitung revisi pemilik per cerita, maksimal tiga kali. Jangan mengunggah ke akun publik tanpa izin terpisah.

## Cek alur dan identitas

Cocokkan inti dan lima tahap **Hook → Masalah → Eskalasi → Klimaks → Punchline** pada trilogi dan tiap episode dengan ID panel dan waktunya. Periksa apakah aksi dan akibatnya terbaca tanpa dialog. Pastikan lelucon selesai sebelum CTA dan fade. Saat menyiapkan produksi, periksa ACC storyboard dan VO yang berlaku.

Ambil master transparan dari `assets/watermark-animasein.png` milik skill animasein. Bandingkan awal, bingkai 1049 dan 1050 pada 30 fps, serta akhir. Ikon putih Instagram, TikTok, YouTube Shorts dan @animasein berbayang ada di atas kiri, lalu atas kanan sejak detik 35 hingga akhir, tanpa kapsul atau warna tambahan. Lihat `scripts/watermark.mjs` pada skill utama. Tahan ekspor yang berbeda dari acuan dan betulkan komposisinya. Simpan aturan QC baru yang berlaku berulang ke skill yang sesuai.

## Tinjau potongan

Tanpa rencana, periksa satu hingga tiga MP4. Dengan rencana trilogi dan satu video, jalankan python3 scripts/periksa.py --plan rencana.json --episode 2 --cuts cek-E2 --deep E2.mp4 sesuai nomor bagian. Untuk tiga video hilangkan --episode. Pakai direktori baru. Setiap JPG memuat frame −2, −1, 0, +1 relatif terhadap potongan internal, dibatasi pada ujung video. Periksa juga sambungan antarepisode secara manual sebelum fade dan setelah pembuka.

Bandingkan kontak tangan, arah mata, penutur dan posisi teks. Perbesar frame asli bila detail meragukan. Periksa watermark dan keterbacaan BERSAMBUNG... atau TAMAT. Catat ID shot serta frame pertama yang salah. Ulangi cuplikan sesudah perbaikan. Acuan [HyperFrames](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/references/lint-validate-inspect.md).

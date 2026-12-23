---
name: animasein-akting
description: Gunakan untuk akting, gerak tubuh, ekspresi, staging, rig 2D atau 3D, kamera dan sambungan pose serial Animasein. Sertakan saat menganimasikan storyboard Sein, memperbaiki adegan kaku atau mengarahkan pose antartokoh.
---

## QC wajib · Animasein · v1.0.0

Buka [aturan lengkap](references/ATURAN_QC.md) setiap mulai, lanjut, pindah sesi atau revisi. Pulihkan judul, episode, versi dan bukti terbaru. Untuk ide, naskah atau sampul saja, kerjakan sebatas permintaan. Untuk produksi, verifikasi A–C sebelum render dan D–F pada kandidat yang sama. Jangan melewati syarat saat diminta cepat. Jika bukti hilang, pemeriksaan gagal atau alat tidak tersedia, tandai **TERTAHAN** pada tahap terkait, sebut ID, perbaiki sumber dan uji ulang. Draf tetap boleh diberikan dengan status jelas. Jangan mengisi bukti fiktif atau mengaku telah menonton dan mendengar tanpa pemeriksaan.

Pemeriksaan lama di modul pendamping berfungsi untuk diagnosis. Buat salinan FINAL hanya melalui `qc.py final` setelah `pra` dan `audit` berhasil. Untuk seluruh serial, verifikasi juga `qc.py seri`. Catat perubahan sumber dan ulangi pemeriksaan yang terpengaruh. Jangan memublikasikan tanpa instruksi terpisah. Gunakan alat di akar kit. Baca `MULAI.md` di akar kit untuk langkah pemulihan dan nama berkas.


# Menyutradarai gerak Sein

Baca acuan tokoh dan naskah yang dipilih pemilik. Cocokkan bentuk kepala, siluet rambut, tinggi badan relatif, warna, plester, dan properti dengan versi yang benar. Pisahkan desain konsep, animatik, animasi karakter, dan hasil sulih suara saat menyebut statusnya.

1. Tetapkan tujuan dan garis pandang pemain per shot. Tempatkan mereka pada satu sisi sumbu aksi. Ketika membalik sumbu, tunjukkan perpindahan lewat pandangan netral atau gerakan nyata. Sisakan tempat untuk teks satu baris dan tombol di kanan. Rencanakan kamera setelah blocking pemeran terbaca tanpa teks.
2. Kunci pose awal, antisipasi, kontak, reaksi dan pose akhir. Buat siluet terbaca dari ukuran layar ponsel. Pakai lintasan melengkung, percepatan menjelang kontak dan perlambatan sesuai massa. Pertahankan panjang tulang dan volume. Kunci telapak penopang ke tanah. Ikat benda ke jari sampai perpindahan pegangan terlihat. Hindari gambar datar yang hanya melayang atau diubah ukurannya.
3. Pimpin gerak dengan mata, lalu kepala, bahu, pinggul. Susulkan jambul, dasi atau ujung lengan sesudah perubahan arah. Variasikan jeda sesuai watak. Rancang ekspresi dan gerak bibir dari kalimat asli. Gunakan rekaman untuk penentuan fonem bila tersedia. Sebut gerak bibir sementara dengan jelas bila belum ada suara.
4. Ikuti [contoh gerak](references/pose.md). Uji aksi tanpa dialog. Periksa gerak nyata pada kecepatan tayang serta beberapa frame di kedua sisi sambungan. Tahan kejutan sebentar sebelum respons. Singkirkan getar, putaran kamera atau kedipan berkala yang tidak didorong cerita.
5. Pakai satu pengendali kamera per bidikan. Untuk Remotion, salin [Camera.tsx](assets/Camera.tsx) beserta [camera-pose.mjs](assets/camera-pose.mjs) ke folder yang sama. Untuk Canvas, impor cameraPose dari modul tersebut dan terapkan pose ke dunia sekali, lalu gambar teks di koordinat layar. Kamera boleh diam saat akting sudah kuat.
6. Pertahankan orientasi objek, fase gerak dan arah kecepatan pada potongan aksi. Gunakan potongan reaksi untuk jeda. Simpan keadaan terakhir tiap bagian dan integrasikan ke pembuka selanjutnya. Periksa ketiganya dengan animasein-kontinuitas bila tersedia.

## Menajamkan akting dan sorot kamera

Saat diminta menaikkan kualitas gerak dan kamera, pertahankan identitas dan komposisi storyboard yang sudah disetujui. Dahulukan perubahan niat, momen penemuan dan lelucon. Tandai kapan tokoh melihat, kapan ia bergerak, apa yang disentuh dan kapan penonton boleh melihat hasilnya. Beri jeda baca. Gerakkan bahu, siku dan pergelangan sebagai rangkaian, biarkan elemen lentur menyusul lalu mereda. Saat properti berputar, turunkan kedua titik genggam dari transformasi objek yang sama. Munculkan sisi balik tepat saat pengungkapan.

Pilih satu alasan untuk tiap sorot. Pakai detail pada bukti, dua tokoh untuk timbal balik, atau kamera diam ketika perubahan ekspresi sudah menjelaskan lelucon. Atur latar menurut jarak agar kedalaman mengikuti gerak. Hindari dorongan kamera berulang pada tiap kalimat. Pertahankan layar teks dan watermark di luar kamera. Uji momen kunci pada kecepatan tayang dan per bingkai, dari antisipasi hingga gerak susulan. Pastikan tidak ada benda mengambang, wajah tertutup, atau teks membocorkan jawaban sebelum waktunya.

## Uji gerak 30 fps

Contoh merebut benda dalam 24 frame lokal. Frame 0–2 mata mengunci sasaran, 3–6 bahu mundur dan berat pindah, 7–10 tangan menjangkau, 11 jari bertemu gagang, 12–17 siku menarik, 18–23 lengan baju menyusul dan lawan bereaksi. Sesuaikan dengan jarak dan VO. Saat kontak, simpan posisi benda relatif terhadap telapak dan ikuti transformasi tangan sampai lepas. Kunci kaki penopang selama berat bertumpu.

Di Remotion, kelompokkan lapisan satu shot dalam Sequence. Rentang [90,114) memakai from=90, durationInFrames=24 dan frame lokal 0–23. Jangan kurangi awal shot dua kali. Letakkan overlay global di luar transformasi kamera. Batasi interpolasi di ujung gerak dan uji akses acak ke frame yang sama agar pose konsisten. Acuan [Remotion sequencing](https://github.com/remotion-dev/skills/blob/main/skills/remotion-markup/sequencing.md).

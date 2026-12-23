# Catatan produksi

Untuk episode baru, cari versi terakhir berdasarkan judul di ruang kerja. Jangan memakai antrean cerita lama sebagai bahan publik.

## Contoh satu panel

- 2.07 · 00:24–00:28 · Dekat ke buku PR. Dito di kanan layar.
- Dito menarik pensil dengan tangan kanan. Ujung tumpul menyentuh sampul dua kali. Sein menahan napas, menutup mulut lalu mengangguk.
- Dito — “Dua ketukan. Artinya gue masih mikir.”
- Sein — “Oke.”
- Sisipkan dua bunyi ketuk di jeda setelah kalimat pertama. Sambung dari arah mata Sein ke guru. Catat posisi pensil dan buku.

## Penutup storyboard setiap episode

Pilih satu adegan aktual yang mengandung pertanyaan visual. Saat membuat thumbnail final, gunakan ekspresi besar, satu benda pemicu dan komposisi terbaca di layar ponsel. Acuan desain terakhir bernama Animasein_Thumbnail_01_Adegan.jpg sampai Animasein_Thumbnail_03_Adegan.jpg. Jaga akhir cerita tetap rahasia.

- TikTok. Mulai dengan kejanggalan adegan. Ajak menebak atau bercerita, lalu gunakan tag yang relevan.
- IG Reels. Tulis konteks yang dekat dengan pengalaman penonton dan ajakan yang terasa wajar.
- YouTube Shorts. Beri judul spesifik, nama seri dan nomor bagian. Lanjutkan dengan deskripsi singkat yang bisa dicari.

## Pemeriksaan teknis

Gunakan Python 3, ffmpeg dan ffprobe. Untuk rencana, jalankan python3 scripts/periksa.py --plan rencana.json. Susun daftar tiga objek berisi fps, frames dan shots. Tiap shot berbentuk [awal,akhir] dalam frame dengan awal inklusif dan akhir eksklusif. Jalankan python3 scripts/periksa.py --deep video.mp4 untuk satu bagian, atau beri ketiga video berurutan. Periksa juga apakah aksi bisa dipahami saat audio dimatikan.

# Animasein · Aturan QC

**Publik** · v1.0.0 · 21 Desember 2026  
Trilogi • 3 × minimal 60 detik

## Cara memakai cadangan

Lampirkan berkas ini bersama proyek. Minta agen membaca ulang sebelum melanjutkan. Untuk pemakaian berulang, simpan isinya sebagai `ATURAN_QC.md` dan tambahkan bagian “QC wajib” ke petunjuk proyek yang sudah ada. Jangan menimpa petunjuk lain. Kit pemulihan di halaman HTML menyediakan pemeriksa dan templat. Jika hanya ada Markdown, laporkan tahap yang bisa dibuktikan. Simpan status final tertahan sampai pemeriksa dijalankan.

## QC wajib · Animasein · v1.0.0

Buka `ATURAN_QC.md` setiap mulai, lanjut, pindah sesi atau revisi. Pulihkan judul, episode, versi dan bukti terbaru. Untuk ide, naskah atau sampul saja, kerjakan sebatas permintaan. Untuk produksi, verifikasi A–C sebelum render dan D–F pada kandidat yang sama. Jangan melewati syarat saat diminta cepat. Jika bukti hilang, pemeriksaan gagal atau alat tidak tersedia, tandai **TERTAHAN** pada tahap terkait, sebut ID, perbaiki sumber dan uji ulang. Draf tetap boleh diberikan dengan status jelas. Jangan mengisi bukti fiktif atau mengaku telah menonton dan mendengar tanpa pemeriksaan.

Pemeriksaan lama di modul pendamping berfungsi untuk diagnosis. Buat salinan FINAL hanya melalui `qc.py final` setelah `pra` dan `audit` berhasil. Untuk seluruh serial, verifikasi juga `qc.py seri`. Catat perubahan sumber dan ulangi pemeriksaan yang terpengaruh. Jangan memublikasikan tanpa instruksi terpisah. Baca `MULAI.md` di akar kit untuk langkah pemulihan dan nama berkas.

## Keputusan pada setiap tahap

| Tahap | Syarat | Status tertinggi |
| --- | --- | --- |
| Ide, naskah atau animatik | Lingkup, versi dan asumsi dicatat | DRAF |
| Sebelum render | A–C lulus, sumber dan rencana cocok, bukti pra tersimpan | SIAP RENDER |
| Setelah enkode | Media, durasi, dekode dan SRT yang diperlukan lolos | LOLOS TEKNIS |
| Penyerahan episode | D–F lulus, catatan spesifik dan kode audit cocok dengan sumber | LULUS EPISODE |
| Penyerahan serial | Semua episode lulus, setiap sambungan aktual terbukti | LULUS SERI |

**Satu temuan menghentikan tahap terkait.** Belum diperiksa, bukti kosong, gagal, identitas edisi keliru atau sumber berubah berarti TERTAHAN. Jangan merata-ratakan nilai, menyalin hasil episode lain atau menukar catatan dengan janji. Untuk syarat bersyarat, tulis keputusan dan bukti jalur yang dipilih. Simpan koreksi tetap dalam acuan yang berversi. Simpan hal khusus satu cerita di catatan proyek. Izin tayang selalu terpisah.

## A · Sumber dan persetujuan

Pastikan bahan yang disetujui bisa dibuka sebelum produksi.

- [ ] **A1 · Pulihkan proyek yang benar**  
  Cek antrean, cerita aktif, giliran berikutnya, versi terakhir dan lingkup ACC. Pertahankan premis, dialog kunci dan lelucon yang dipilih. Lanjutkan pekerjaan tersisa tanpa mengulang persetujuan yang masih berlaku.

- [ ] **A2 · Cocokkan format dan durasi**  
  Satu cerita berisi tepat tiga episode vertikal 9:16. Tiap episode minimal 60 detik atau 1.800 frame pada 30 fps. Bidik 65–80 detik. Uji baca alami. Jangan mengulur fade atau membekukan pose untuk mengejar durasi.

- [ ] **A3 · Buktikan persetujuan sebelum render**  
  Catat ACC konsep, naskah dan storyboard bergambar untuk versi serta episode yang dikerjakan. Satu persetujuan bisa mencakup beberapa tahap bila jelas. VO yang dikirim sendiri tidak mengesahkan panel. Jika bahan kurang, lanjutkan sebatas draf.

- [ ] **A4 · Kunci sumber suara dan hak pakai**  
  Dengarkan VO lengkap episode ini. Dahulukan rekaman yang diminta pemilik. Jika membuat VO, cocokkan peran dan suara terverifikasi pada daftar pribadi. Catat sumber aset orisinal atau berizin. Jangan mengganti suara, penyedia atau aset diam-diam.

**Bukti** — Catat rujukan ACC, judul, revisi, nomor episode, rekaman dan sumber aset.

## B · Cerita dan storyboard

Periksa cerita tanpa suara sebelum mengunci waktu.

- [ ] **B1 · Uji hubungan sebab dan akibat**  
  Tulis inti satu kalimat. Buka 0–3 detik dengan tindakan ganjil Sein. Tunjukkan tujuan, akal pendek, bukti visual dan akibatnya. E1 menanam petunjuk, E2 memuat pilihan tokoh lain yang membalik keadaan, E3 membayar petunjuk dan menyelesaikan akibat.

- [ ] **B2 · Petakan lima tahap**  
  Tulis Hook → Masalah → Eskalasi → Klimaks → Punchline untuk keseluruhan cerita dan tiap episode. Cantumkan waktu, ID panel, tindakan spesifik dan tahap setiap shot. Beri lelucon utuh tiap bagian. Jika E2 bisa dibuang tanpa mengubah akhir, benahi pilihan tokoh lain.

- [ ] **B3 · Tetapkan satu naskah induk**  
  Beri ID setiap ucapan, penutur dan dialog persis. Pisahkan arahan ekspresi, jeda, efek, gerak dan teks layar dari teks rekaman. Sein memakai gue/lu dengan teman dan saya/Bu dengan guru. Jangan menambah dialog untuk tokoh yang absen.

- [ ] **B4 · Pastikan panel siap dimainkan**  
  Per panel 9:16, tulis ID stabil, batas frame [awal, akhir), ukuran, posisi, aksi, ekspresi, kamera, aset, bunyi, penutur, ID dialog dan keadaan masuk serta keluar. Pisahkan estimasi dari waktu terukur. Jangan sisakan celah, tumpang tindih atau shot kosong. Uji aksi tanpa suara dan sambungan lewat gerak, benda, tatapan atau bunyi.

**Bukti** — Tunjukkan ID dan waktu petunjuk awal, perubahan keadaan, serta frame yang membayar petunjuk.

## C · Akting dan kamera

Kunci posisi, pose kontak dan perubahan pegangan pada panel.

- [ ] **C1 · Bandingkan desain yang disetujui**  
  Periksa dua jambul hitam, plester hidung dan gigi renggang Sein. Jaga rambut keriting serta tinggi Dito, kacamata merah dan bob Bu Rani. Cocokkan Vina, Mak, figuran, seragam, aksesori dan palet dengan model yang disetujui.

- [ ] **C2 · Buat gerak yang bisa dibaca**  
  Uji pose awal → antisipasi → kontak → reaksi → gerak susulan → pose akhir. Mata memimpin kepala, bahu lalu pinggul. Gunakan lintasan melengkung, percepatan dan perlambatan sesuai massa. Tahan kejutan sebelum reaksi. Hindari gambar datar yang sekadar digeser atau diperbesar.

- [ ] **C3 · Periksa tumpuan dan pegangan**  
  Kunci telapak saat menahan berat. Pertahankan panjang tulang, volume, jumlah jari terlihat dan kontak lantai. Ikat properti ke jari hingga perpindahan pegangan terlihat. Untuk benda berputar, hitung dua titik genggam dari transformasi yang sama. Tolak tangan tembus dan benda melayang.

- [ ] **C4 · Jaga arah dan fokus**  
  Tandai sumbu aksi, arah mata, jam, cahaya dan arah gerak. Gunakan gerak terlihat atau bidikan netral saat melintasi sumbu. Pakai satu pengendali kamera per shot. Pilih detail untuk bukti, dua tokoh untuk respons atau kamera diam. Letakkan teks dan watermark di luar kamera. Uji siluet serta ruang antarmuka kanan dan bawah.

**Bukti** — Tulis ID shot, frame kontak, tangan pemegang, kaki tumpu dan alasan perpindahan kamera.

## D · Suara dan subtitle

Gunakan master hasil enkode. Tandai kata pertama dan terakhir.

- [ ] **D1 · Gunakan satu acuan waktu**  
  Hitung batas dari waktu absolut × fps, bulatkan satu kali. Turunkan kamera, bibir, teks, SRT dan sorotan dari batas yang sama. Jika VO berubah, hitung ulang cue terdampak dan sambungan selanjutnya. Jangan menggeser semua subtitle untuk satu kata.

- [ ] **D2 · Uji mulut dan pergantian penutur**  
  Dengarkan dari awal hingga kata terakhir. Hanya tokoh yang terdengar boleh mengucapkan dialog. Cek konsonan bibir b, p, m, bentuk vokal, bisikan, perpindahan suara dan mulut istirahat saat hening. Pertahankan jeda komedi dan tempo alami.

- [ ] **D3 · Baca pada layar ponsel**  
  Satu baris putih dengan tepi gelap tipis, rata tengah di zona bawah aman. Sorot kata kunci oranye #FF6A1B sejak kata terdengar. Pecah pada batas frasa. Cocokkan SRT dengan dialog tanpa membocorkan kejutan atau menutup wajah dan bukti.

- [ ] **D4 · Dengarkan efek dan keheningan**  
  Cek Real SFX, Earshot dan Openverse sesuai adegan. Tempatkan puncak bunyi pada frame kontak. Gunakan foley nonmusik dan suasana berlisensi terverifikasi. Turunkan efek saat bisikan. Periksa distorsi, suara ganda, kata akhir dan ekor efek setelah enkode. Catat alat yang tidak tersedia dan sumber pengganti.

**Bukti** — Cantumkan timecode ucapan, giliran penutur, sorot kata, frame efek kontak dan hasil dengar.

## E · Sambungan dan identitas

Putar semua potongan. Bandingkan frame bersebelahan.

- [ ] **E1 · Telusuri setiap potongan**  
  Bandingkan frame −2, −1, 0, +1 dari setiap cut. Periksa posisi, tangan, jari, arah dan fase gerak, tatapan, properti yang muncul kembali, cahaya, penutur dan posisi teks. Putar lagi pada kecepatan tayang. Perbesar frame sumber jika detail meragukan.

- [ ] **E2 · Uji batas episode**  
  Bandingkan pose terakhir sebelum fade dengan pembuka berikutnya pada E1 → E2 dan E2 → E3. Jika E2 berubah, periksa kedua batas. Untuk satu episode, cocokkan dengan panel tetangga dan tandai video yang belum tersedia. Seri baru lulus setelah kedua pasangan video diperiksa.

- [ ] **E3 · Verifikasi watermark**  
  Gunakan PNG transparan asli 468 × 108 dari Vina 03 Sinkron. Ikon Instagram, TikTok, YouTube Shorts lalu @animasein putih berbayang. Pada 1080 × 1920, posisi (56,186) untuk frame 0–1049 dan (556,186) sejak frame 1050 atau 35 detik. Gambar paling akhir, termasuk selama fade. Bandingkan 0, 1049, 1050 dan akhir. Tolak kapsul, duplikasi, ubahan warna dan wajah tertutup.

- [ ] **E4 · Tuntaskan lelucon sebelum penutup**  
  Tampilkan reaksi terakhir, baru CTA singkat yang relevan. Pudarkan gambar menuju BERSAMBUNG... pada E1 dan E2, TAMAT pada E3. Sediakan waktu baca tanpa memotong VO. CTA tanpa rekaman menjadi teks. Jangan tampilkan nama tahap cerita.

**Bukti** — Catat dua ID shot, hasil cek frame 0, 1049, 1050, akhir dan titik mulai fade.

## F · Ekspor dan penyerahan

Tinjau kandidat yang sama dengan berkas yang akan diserahkan.

- [ ] **F1 · Ukur berkas nyata**  
  Wajib MP4 H.264, 1080 × 1920, 30 fps, minimal 60 detik, audio AAC 48 kHz, selisih durasi audio dan video maksimal 0,08 detik. Jumlah frame harus sama dengan rencana. Jalankan pemeriksaan mendalam dan periksa level setelah enkode.

- [ ] **F2 · Tonton dan dengarkan sampai selesai**  
  Putar ekspor penuh, periksa satu gambar tiap detik, frame awal, detik 3 dan 15 jika tersedia, tengah dan akhir. Tinjau setiap indikasi hitam, gambar beku, puncak suara dan jeda. Catat alasan jeda yang disengaja. Ulangi bagian kritis per frame dan pada ukuran ponsel. Jangan menyatakan lulus berdasarkan metadata saja.

- [ ] **F3 · Periksa kelengkapan hasil**  
  Ambil thumbnail dari adegan hook aktual sebelum fade, tanpa bocoran. Pertahankan templat. Setelah panel terakhir tiap episode, letakkan tiga deskripsi berbeda untuk TikTok, IG Reels dan YouTube Shorts. Cocokkan MP4, SRT, jalur audio, durasi terukur dan status VO.

- [ ] **F4 · Tutup semua temuan**  
  Catat episode, ID shot, frame pertama yang salah, gejala, perbaikan sumber, pemeriksa dan hasil uji ulang. Simpan versi sebelumnya. Maksimal tiga putaran revisi pemilik per cerita. Koreksi teknis, kiriman VO dan kelanjutan produksi tidak memakai jatah. Persetujuan QC tidak memberi izin publikasi.

**Bukti** — Catat hasil putar, durasi terukur, level, temuan, perbaikan dan hasil uji ulang. Sebut file pendamping.

## Acuan khusus pemilik

Pertahankan pilihan suara berikut sampai ada koreksi pemilik. Verifikasi ID dan sumber sebelum membangkitkan VO. Jika hanya nama yang tersedia, cocokkan identitasnya. Jangan mengarang ID. Utamakan rekaman yang pemilik kirim untuk dipakai.

| Peran | Suara ElevenLabs |
|---|---|
| Sein | Agastya - Sad & Emotional Character · DxFkVhc3AcOOD5PDocqv |
| Dito | Fahri - Clear Indonesian Storyteller · m7NzQFdnASMlK36dQy11 |
| Bu Rani / Bu Guru | Indah - Expressive, Clean, Deep, Relaxed · m6elNOMAsoqePTs244dg |
| Vina | Honeypie - Warm, Youthful and Friendly · 3AwU3nHsI4YWeBJbz6yn |
| Mak Sein | Shea Momogi - Calm, Soothing and Warm |
| NPC / serentak | https://elevenlabs.io/voices/audVuvAPzte98bJzmu6p |

Untuk produksi baru, pakai `assets/watermark-animasein.png` serta `scripts/watermark.mjs` dari folder utama. Ukur kedua sisi perpindahan logo di detik 35. Cocokkan penutup juga. Periksa sejak storyboard bergambar. Uji pose dengan pengendali di folder gerak, lalu jalankan pemeriksaan rencana dan potongan jika diperlukan. Saat sumber lama menyebut pasangan angka, gunakan objek shot lengkap untuk pemeriksaan final.

Periksa Real SFX untuk penempatan, Earshot untuk foley nonmusik dan Openverse untuk suasana sesuai adegan. Utamakan CC0, periksa izin di sumber dan catat URL serta kredit. Simpan efek di `assets/Animasein/sfx`. Jika alat gagal, pakai aset berizin yang tersedia dan catat keterbatasan. Jangan memasang paket bernama sama dari sumber yang berbeda.

Sumber pemulihan audio tersedia pada [Real SFX](https://github.com/Clipwing/skills/tree/main/skills/real-sfx), [Earshot](https://github.com/Leonxlnx/earshot) dan [Openverse](https://openverse.org/). Tidak ada layanan yang otomatis dipanggil oleh pemeriksa.

## Serah terima antar sesi

Simpan bukti per episode dan versi. Gunakan format berikut untuk setiap temuan. Salin satu baris per masalah dan simpan jejak setelah diperbaiki.

| Versi / episode | ID QC / shot | Waktu / frame | Gejala | Perbaikan sumber | Bukti uji ulang | Pemeriksa / hasil |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Contoh catatan fiktif — E2-S04, frame 613. Benda loncat ke kiri tanpa perpindahan pegangan. Kaitkan benda ke tangan kanan sampai frame kontak. Periksa ulang frame 611–615 dan putar sambungan. Status tetap TERTAHAN sampai uji ulang dicatat.

Setelah pindah sesi, laporkan judul, episode, versi, tahap terakhir yang terbukti, temuan terbuka dan tindakan berikutnya. Jika berkas berubah, buat folder versi baru, pertahankan bukti persetujuan yang masih berlaku dan ulangi cek teknis serta tinjauan terkait. Jangan menimpa versi terdahulu.

## Batas pemeriksaan

Pemeriksa menahan pembuatan salinan FINAL melalui jalurnya. Pemeriksa tidak menilai kejujuran catatan, kualitas akting, identitas piksel watermark, kesesuaian setiap fonem, atau izin aset. Tinjau sendiri hal tersebut. Salinan lokal bisa diedit dan file bisa disalin lewat alat lain. Simpan cadangan bersih terpisah dan cocokkan daftar SHA-256 saat memulihkan.

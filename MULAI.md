# Animasein · Mulai

Skill publik untuk trilogi animasi 2D @animasein di TikTok, Instagram Reels, dan YouTube Shorts.

## Pasang

1. Jadikan akar repo ini folder kerja agen.
2. Baca `AGENTS.md`, `ATURAN_QC.md`, dan `skills/animasein/SKILL.md`.
3. Jalankan `python3 qc.py integritas` dari akar repo. Jika berkas tidak cocok, pulihkan dari salinan repo ini.

Pemeriksaan video memakai Python 3.9+, FFmpeg, dan ffprobe. Tidak ada unggahan otomatis ke akun publik.

## Alur satu episode

Semua perintah dijalankan dari akar repo. Ganti E1 sesuai episode. Pakai folder baru untuk setiap revisi.

1. `python3 qc.py baru E1`
2. Isi `E1/rencana.json` dan `E1/bukti.json`. Jika ada dialog, taruh satu VO acuan bernama `vo.wav` atau `vo.mp3`.
3. `python3 qc.py pra E1` — hanya SIAP RENDER yang mengizinkan render.
4. Simpan hasil sebagai `E1/kandidat.mp4` dan, jika ada dialog, `E1/teks.srt`.
5. `python3 qc.py audit E1` — putar kandidat, tinjau frame, tutup temuan.
6. Isi bukti D–F dan kode audit, lalu `python3 qc.py final E1`.
7. Setelah tiga episode lulus, `python3 qc.py seri E1 E2 E3`.

Izin tayang selalu terpisah dari lulus QC.

## Skill

| Skill | Dipakai untuk |
| --- | --- |
| `animasein` | Ide sampai ekspor satu trilogi |
| `animasein-trilogi` | Naskah dan storyboard tiga bagian |
| `animasein-akting` | Gerak, pose, dan kamera |
| `animasein-kontinuitas` | Sambungan, identitas, dan cek MP4 |
| `animasein-master-asset-library` | Status aset; SPEC_ONLY belum boleh dipakai sebagai model jadi |

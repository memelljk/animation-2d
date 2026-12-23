# Animasi 2D · standar @animasein

Skill untuk membuat animasi 2D pendek mengikuti standar kanal **@animasein** di TikTok, Instagram Reels, dan YouTube Shorts.

Satu cerita adalah trilogi: tepat tiga episode vertikal 9:16, masing-masing minimal 60 detik, 1080×1920, 30 fps.

## Isi

- `skills/animasein` — alur utama dari ide sampai ekspor
- `skills/animasein-trilogi` — cerita, naskah, dan storyboard
- `skills/animasein-akting` — akting, pose, dan kamera
- `skills/animasein-kontinuitas` — sambungan episode dan pemeriksaan video
- `skills/animasein-master-asset-library` — gerbang aset; registry awal masih SPEC_ONLY
- `ATURAN_QC.md` dan `qc.py` — pemeriksaan A–F sebelum sebuah episode dinyatakan lulus
- `agents/` — sembilan agen kru, masing-masing satu tugas produksi

## Pakai di agen

Minta agen membaca skill yang sesuai, misalnya:

```text
Baca skills/animasein/SKILL.md dan ATURAN_QC.md. Ikuti standar @animasein untuk TikTok, Instagram, dan YouTube.
```

Atau pasang skill dari repo ini:

```bash
npx skills add memelljk/animation-2d --skill animasein
```

## Standar tayang

- Format: MP4 H.264, 1080×1920, 30 fps, audio AAC 48 kHz
- Cerita: Hook → Masalah → Eskalasi → Klimaks → Punchline
- Watermark: ikon Instagram, TikTok, YouTube Shorts, lalu @animasein
- Setiap episode ditutup dengan tiga deskripsi berbeda untuk TikTok, IG Reels, dan YouTube Shorts
- Lulus QC tidak memberi izin unggah

## Yang tidak ikut di repo ini

Cadangan proyek, naskah episode, rekaman suara, dan catatan produksi lama tetap di arsip sumber. Repo ini berisi skill, aturan, pemeriksa, dan master watermark yang dibutuhkan agar standar itu bisa dijalankan.

## Cek

```bash
python3 qc.py integritas
python3 skills/animasein/scripts/periksa.py --help
```

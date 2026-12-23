# Kru animasi 2D @animasein

Sembilan agen. Masing-masing satu tugas dalam pembuatan trilogi animasi 2D standar @animasein untuk TikTok, Instagram Reels, dan YouTube Shorts.

| Agen | Tugas |
| --- | --- |
| `sutradara` | Mengunci brief, format 9:16, durasi, dan urutan kerja |
| `penulis-naskah` | Menulis naskah berketukan |
| `storyboard` | Mengubah naskah menjadi daftar shot |
| `desain-karakter` | Mengunci rupa tokoh dan properti |
| `animator` | Merencanakan gerak, kontak, dan kamera |
| `pengisi-suara` | Menyiapkan naskah bacaan dan arah suara |
| `suara-musik` | Menyusun musik, efek, dan suasana |
| `caption` | Menulis teks layar yang mengikuti ucapan |
| `editor-qc` | Memeriksa kelengkapan dan kelayakan paket |

Alur: sutradara → penulis-naskah → storyboard → desain-karakter → animator → pengisi-suara → suara-musik → caption → editor-qc.

Aturan produksi ada di `skills/animasein/` dan `ATURAN_QC.md`. Agen ini menyusun paket peran masing-masing.

## Coba satu agen

```bash
cd agents/sutradara
npm install
npx --yes @grok/agent-sdk@0.8.7 validate --dir .
npx --yes @grok/agent-sdk@0.8.7 tool call crew_brief --dir . --input '{"topic":"Sein ketahuan guru"}'
```

Ganti `sutradara` dengan slug peran lain. Jangan `serve` folder `agents/` sekaligus.

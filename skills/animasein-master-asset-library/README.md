# Animasein Master Asset Library V1.0
Standar produksi untuk Animasein dan Han. Library ini berisi spesifikasi dan registry, bukan model 3D atau rig yang telah dirender. Kedua serial memiliki namespace karakter dan aset identitas terpisah.

## Hard gates
1. Visual: referensi nyata berizin, proporsi, material, tekstur, detail; produk belum terverifikasi tidak boleh diklaim resmi.
2. Rig: pivot, joint, batas gerak, skala dan attachment point sesuai fungsi.
3. Behavior: action → contact → response → consequence → continuity.
4. Motion: kecepatan, arah, kontak, momentum dan secondary motion sesuai konteks. Aset yang wajar diam tetap diam.
5. Audio: efek sesuai kejadian dan frame; VO, subtitle, lipsync sinkron.
6. QC: inspeksi storyboard, uji rig, render close-up dan wide shot, inspeksi frame dan playback normal; kegagalan wajib diperbaiki. Tidak boleh menandai PASS tanpa bukti.

## Pipeline
Referensi → asset sheet → model/texture → rig → behavior → motion test → approval → scene integration → final QC. Setiap aset memiliki ID, versi, sumber, lisensi, skala, status, dan bukti pengujian. Status: SPEC_ONLY, MODEL_READY, RIG_READY, TESTED, APPROVED. Registry awal semuanya SPEC_ONLY.

## Trilogi Salah Grup
Episode 1: layar chat, rekam VN dengan timer/waveform sesuai VO, kirim ke grup, hapus lokal, balasan guru. Episode 2: spidol kontak papan, tulisan muncul, penghapus menghapus area kontak, kursi dan karakter latar. Episode 3: playback VN, sapu menyentuh lantai dan memindahkan kotoran. Gunakan fixture chat fiktif tanpa data pribadi. Verifikasi UI terhadap referensi versi aplikasi yang dipilih. Jangan memproduksi video sebelum naskah/storyboard dan VO disetujui.

## Acceptance tests
Roda: sudut putar = jarak tempuh/radius untuk rolling tanpa slip; pedal, crank dan kaki sinkron. Pohon: deformasi daun/ranting berakar, respons angin koheren. HP: sentuhan tepat, state berubah, timer dan audio cocok. Spidol: jejak muncul di titik kontak. Sapu: kotoran berpindah saat kontak, tidak teleport. Semua tes memerlukan bukti render; template QC disediakan.

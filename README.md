# SALVIA

**Every Life Deserves Safety**

SALVIA adalah game petualangan 3D tentang kesiapsiagaan bencana yang inklusif. Ceritanya berlangsung di kampus Universitas Brawijaya. Pemain menjadi Vicent, mahasiswa FILKOM yang menyusun rencana evakuasi bersama teman-temannya saat alarm gagal terdengar, lift berhenti, dan banjir menutup jalan.

> Hambatan dalam keadaan darurat tidak selalu berasal dari kondisi seseorang, tetapi juga dapat muncul dari lingkungan yang belum dirancang untuk mengakomodasi kebutuhan setiap orang.

![Potret dari dalam game](Docs/tampilan.jpg)

## Isi permainan

- Lima babak cerita dengan gempa, listrik padam, dan banjir.
- ACCESS LAB dengan 14 mini-game dan catatan yang mencantumkan sumbernya.
- Teks sampai 200%, kontras tinggi, mode kurangi gerak, dan pilihan bermain dengan papan ketik saja.

Status: Beta, versi 1.4.0, untuk PC Windows.

## Membuka proyek

1. Pasang [Git LFS](https://git-lfs.com) sebelum mengunduh, karena model, tekstur, dan suaranya disimpan di sana (sekitar 520 MB).
2. Unduh proyeknya.

   ```
   git lfs install
   git clone https://github.com/aqillanauval/SALVIA.git
   ```

3. Buka foldernya lewat Unity Hub dengan Unity **6000.3.31f1**.
4. Buka `Assets/_RWB/Adegan/KampusUB.unity` lalu tekan Play.

Versi Windows bisa dibuat lewat **File > Build Profiles**.

## Tombol

| Tombol | Kegunaan |
|---|---|
| W A S D | Berjalan |
| Mouse atau tombol panah | Melihat sekeliling |
| SHIFT | Berlari |
| E | Bicara dan memakai benda |
| F | Mengukur |
| M | Peta |
| TAB | Dasbor tim |
| Q | Tas |
| ESC | Jeda |

Gamepad juga bisa dipakai.

## Isi folder

| Folder | Isi |
|---|---|
| `Assets/_RWB/Kode` | Kode permainan |
| `Assets/_RWB/Kode/Aturan` | Aturan misi, diuji di `Assets/_RWB/Tes` |
| `Assets/_RWB/Resources/naskah` | Semua percakapan |
| `Alat/blender` | Skrip Blender pembuat gedung, tokoh, dan suara |
| `SumberBlender` | Berkas Blender |
| `Situs` | Situs edar permainan. Jalankan `npm install` lalu `npm run dev` di dalamnya |
| `Docs/CATATAN.md` | Catatan pengembangan |

## Batasan

- Ruang, tangga, dan semua hambatan di permainan ini rekaan dan bukan hasil survei.
- Angka air, waktu, dan undakan disederhanakan untuk permainan. Ikuti petunjuk resmi saat bencana sungguhan terjadi.
- Materinya belum diperiksa ahli kebencanaan, komunitas Tuli, atau pemain dengan kebutuhan akses.
- Universitas Brawijaya, FILKOM, dan layanan disabilitasnya bukan pengembang dan bukan mitra resmi SALVIA.

## Kredit

Dikembangkan oleh tiga mahasiswa Pendidikan Teknologi Informasi Universitas Brawijaya. Nama mereka ada di halaman Tentang di dalam game. Foto tim tidak disertakan di repo ini, jadi bingkainya kosong bila proyek dijalankan dari sini.

- Letak dan bentuk gedung: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, lisensi ODbL.
- Letak dan tinggi pohon: peta tinggi kanopi Meta dan WRI.
- Huruf: Inter dan Erica One, lisensi SIL Open Font License. Teks lisensinya ada di `Assets/_RWB/Antarmuka`.

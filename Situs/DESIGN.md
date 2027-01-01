# Rancangan visual situs SALVIA

Satu gagasan: **halaman ini adalah jalur evakuasinya.** Vicent berjalan di deret titik kuning dari pulau ke pulau mengikuti gulir, dan tombol unduh menunggu di titik kumpul. Semua bentuk berasal dari permainan: huruf logo, pulau, ubin pemandu, dan tokohnya.

## Warna

| Nama | Nilai | Dipakai untuk |
|---|---|---|
| malam | `#17283F` | garis tepi stiker, teks di atas warna terang |
| terung | `#2C1454` | latar gelap, teks di atas lavender |
| ungu | `#6A3DB8` | panel, tanda pilihan |
| kuning | `#FFC93C` | jalur, tombol utama, tanda aktif |
| jingga | `#F26A2E` | peringatan, aksen pada gambar |
| toska | `#13796F` | latar ACCESS LAB |
| kabut | `#F1EAFB` | latar bagian baca |
| putih gading | `#FFF6E4` | tepi luar stiker, teks di atas gelap |

Teks minimal 4,5:1. Di atas langit 3D selalu ada bayangan `terung` di belakang teks.

## Huruf

- **Erica One**: judul saja, ukuran 32 px ke atas, huruf biasa (bukan kapital semua).
- **Inter** 400, 600, 800: semua teks lain. Isi 17–19 px, tinggi baris 1,6, panjang baris paling banyak 62 huruf.
- Tangga ukuran: 15, 17, 20, 25, 34, 48, 72.

## Bentuk

- Stiker: tepi `malam` 3 px, tepi luar gading, bayangan padat ke bawah tanpa kabur. Hanya untuk benda yang bisa ditekan dan logo.
- Panel teks tidak berbingkai. Pemisahnya ruang, warna latar, dan jalur kuning.
- Ubin garis berarti jalan terus, ubin titik berarti berhenti. Titik dipakai di setiap tempat pengunjung perlu melakukan sesuatu.

## Gerak

- Yang terikat gulir memakai GSAP ScrollTrigger dan digerakkan Lenis. Yang terikat tombol memakai Motion. Keduanya tidak menyentuh elemen yang sama.
- Kedip paling banyak satu kali per detik.
- "Kurangi gerak" mematikan Lenis, guncangan, hujan, petir, dan penerbangan kamera. Isinya tetap lengkap.
- Tanpa WebGL, gambar pulau dari permainan menggantikan dunia 3D.

## Dunia 3D

- Gedung di pulau dan maket kampus dipotong dari model permainannya (`Assets/_RWB/Model/kampus.rwb`) lewat `npm run model`, jadi tidak ada gedung karangan khusus situs.
- Lampu jendela mengikuti suasana: penuh saat senja dan malam, padam saat listrik padam di babak banjir.
- Pulau di babak cerita bisa diseret untuk dilihat dari sisi lain. Kameranya kembali lurus begitu pengunjung menggulir.
- Maket kampus memakai data jalan dan tinggi air yang sama dengan permainannya. `npm run tes` menjaga datanya.

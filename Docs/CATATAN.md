# Catatan kelanjutan
Nama permainan: **SALVIA**, slogan "Every Life Deserves Safety". Folder proyek dan namespace `RWB` sengaja memakai nama kerja lama supaya rujukan tidak putus.
Versi Windows: `Build/SALVIA-<versi>/SALVIA.exe`. Folder data: `%USERPROFILE%/AppData/LocalLow/Tim SALVIA/SALVIA`.
Unity 6000.3.31f1, URP, Windows, tanpa Unity Cloud. Model dibuat di Blender 5.3 (gedung, perabot, benda, pohon, bake cahaya, gambar tes, suara).
Bentuk asal kampus dan tokoh dari three.js, lalu diolah Blender.

## Letak barang
- `Alat/blender/*.py`: pembuat model. Jalankan `bash Alat/blender/bl.sh <skrip.py> ekspor`; hasilnya langsung ke `Assets/_RWB/Model` (cahaya di `Model/cahaya`). Satu proses Blender saja sekaligus.
  gedung_f.py, samantha.py, rumah.py, lab.py (ruang dalam), luar_f.py dan luar_s.py (kulit luar untuk adegan ruang dalam, `jadi` untuk mengekspor), olah_kampus.py, olah_tokoh.py, benda.py, tes.py (gambar tes), suara.py (python biasa di dalam Blender).
- Motor: semuanya dari `Alat/blender/motor.py` (lima bentuk, 14 paket di `PAKET`, tiga rincian; tanpa nama dan logo merek). Pasang di skrip lain dengan `buat(R, paket, letak, putar)`. Setelah mengubahnya: ekspor ulang `benda.py`, `bencana.py`, `tentang.py`; `gedung_f.py ganti motor_0 motor_1 motor_2` dan `lab.py ganti lab_m_motor` (tanpa memanggang ulang cahaya).
  Parkiran kampus (3.741 motor): `olah_kampus.py` memanggil `motor.kampus`, yang membagi motor lama ke jenis `motor-<paket>` menurut perbandingan `RAMAI` dan warna `CAT`. Warna butir hanya mengenai cat; bahan lain ditandai nyala -1 (`Susun` di `RWBInti.hlsl`).
  Memeriksa: `motor.py samping|dekat|intip|rinci …` (potret ke `kerja/`), `motor.py balik 0` (muka terbalik tampil merah), dan `AgentScripts/Motor.cs` (di dalam game).
- `Alat/pengekspor`: pengekspor three.js untuk bentuk asal kampus dan tokoh. Tidak perlu dijalankan lagi kecuali bentuk asalnya berubah.
- `Assets/_RWB/Editor/ImporRWB.cs`: pengimpor `.rwb`. Naikkan nomor versinya bila format atau isinya berubah.
- `Assets/_RWB/Kode/Aturan`: aturan misi, C# murni, diuji `Assets/_RWB/Tes`. Angkanya mengikuti tabel GDD.
- `Assets/_RWB/Resources/naskah/*.txt`: semua percakapan. Bisa diubah tanpa menyentuh kode.
- `AgentScripts/Susun.cs`: menyusun ulang scene (`Susun.Aset`, `Susun.Dalam`, `Susun.Luar`).
  Setelah ruang dalam di-bake ulang, jalankan `Susun.Dalam`:
  `AccessLab,lab,1.6,1.4,1.75,-2,8,1.2` | `GedungF,gedung_f,0,9.5,1.7,-6,9.5,1.4` | `SamanthaKrida,samantha,0,0,3,0,12,2` | `RumahLayanan,rumah,0,0,1.6,2,2,1.4`
  `Susun.Kampus` memotret kampus untuk latar di balik jendela (jalankan sebelum `Susun.Dalam`, hanya bila kampusnya berubah):
  `GedungF,-12,-33,0,-33,-27.5,43,30,57,13,-43,-8` | `SamanthaKrida,170,79,0,140,86,205,150,24,12,171,112` | `RumahLayanan,125,54.9,90,133.4,40,160,70,14,3,164,54.7`
  `Susun.Setel` mengisi nama, ikon, dan layar untuk versi Windows.
- `Assets/_RWB/Kode/Robot.cs`: robot penguji, tidak ikut di versi akhir. Di Editor (mode Play): `RWB.Robot.Main(0,4)`; `Robot.Potret="q_"` memotret tiap interaksi ke `Screenshots/`.
  Di versi uji Windows: `Build/Uji/RWB.exe -uji 0,4,1,1` (misi awal, misi akhir, skala waktu, mutu 0-2). Hasil dan kelancarannya ditulis ke `uji.txt` di folder data game. Nilai kelima memilih mini-game, misalnya `5,5,4,1,jalan!+ramp`. Tanda `!` berarti robot menjawab keliru dulu, dan `!` saja berlaku untuk semuanya.
  `RWB.exe -tekan` menguji papan ketik dan mouse dari menu sampai bermain (`tekan.txt`), `RWB.exe -ukur` mencari bagian gambar yang berat (`ukur.txt`).
- `Kode/Beranda.cs` latar menu (kamera menyorot tujuh tempat, tokohnya bisa disapa), `Kode/Menu.cs` isi menu, `Kode/Logo.cs` logo dan animasi pembuka, `Kode/Pembuka.cs` film cerita (satu metode per adegan), `Kode/GarisRute.cs` garis menyala.
- Bentuk tampilan digambar `Kode/Rupa.cs` (stiker, kertas, buku, blok, sobek, pita, papan, layar, dan lainnya) dan dipilih dari `Gaya.uss` lewat `--rupa`. Jangan memakai kotak polos kecuali di kelas `.kontras`, yang memang sengaja polos (`--rupa:"kosong"`).
- `Huruf3D` (di `Kode/Bencana.cs`) menulis kata timbul di dalam ruang ("GEMPA!"). `Alat/blender/pulau.py` membuat lima gambar pulau di layar Pilih misi.
- Halaman Tentang: naskah dan panel di `Kode/Tentang.cs` (sepuluh bab, `BukaBab(n)`), pulau 3D-nya `Kode/Komidi.cs`, sudut kameranya larik `T` di `Kode/Beranda.cs`. Modelnya dari `Alat/blender/tentang.py jadi`, foto tim dari `Alat/blender/foto_tim.py`. Potret semua bab: `SumberModelRWB/tentang.sh awalan "1,2.12,3.1u" "100,200k" kolom lebar`. Jangan menyunting Gaya.uss selagi Play karena tema dasarnya ikut hilang.
- `Kode/Bencana.cs` semua efek gempa, `Kode/Banjir.cs` permukaan air tiap ruas dan benda hanyut, `Kode/Cuaca.cs` hujan, petir, dan senter. Efek baru harus menghormati `kurangiGerak`, `modeTenang`, `guncangan`, dan `peringatanIsi`, serta tidak berkedip lebih dari tiga kali per detik.
  Selama banjir kamera menyimpan gambar layar (`Banjir.Cermin`) supaya `RWBAir.shader` bisa memantulkan gedung dan orang; di mutu rendah pantulan ini mati.
- `Kode/Keramaian.cs` mahasiswa figuran (m1-m4, p1-p4, s01-s17) dan dosen (d1-d3) di kampus dan gedung, termasuk panik saat bencana.
- `AgentScripts/Rumput.cs`: `Rumput.Buat` menanam ulang rumput 3D di sekitar rute. Jalankan bila jalan atau taman kampus berubah.
- `Kode/TokohRasa.cs` raut, tatapan, dan gerak tangan; `Kode/Sekitar.cs` reaksi semua tokoh terhadap gempa, hujan, bunyi, dan kedatangan Vicent.
- `Kode/Aturan/Lab.cs` (nilai mini-game, dites) dan `Kode/Lab/*`: ACCESS LAB. `DataMini` = data tiap mini-game, `MiniGame` = kerangka bersama, `PanelLab` = panel dan Buku Saku, `DataMateri` = catatan pengetahuan beserta sumber dan tautannya, 14 berkas sisanya = isi tiap mini-game, `RuangLab` = misi nomor 5. Percakapan di `naskah/lab.txt`.
  Level peragaan Sign It! baru muncul bila enam video ada di `Assets/StreamingAssets/isyarat/`: `gempabumi`, `evakuasi`, `jalurevakuasi`, `titikkumpul`, `peringatandini`, `tassiaga` (.mp4). Rekam bersama penutur Tuli atau minta izin Pusbisindo; jangan memakai isyarat karangan. Sebelum ada videonya, pemain diarahkan ke Glosarium Digital Pusbisindo.
  Mini-game baru harus punya sedikitnya tiga catatan di `DataMateri` dengan sumber yang bisa dibuka.
  Semua pilihan, juga yang keliru, harus terlihat akibatnya di ruang 3D. Di `MiniGame`: `Coba(benda)` memasang benda sementara, `Peran(...)` menjalankan adegannya, dan `pulih` mengembalikan ruangan sebelum pilihan berikutnya. `Listrik(nyala)` memadamkan ruang, `Tulisi(kartu, teks)` menulis di kartu papan, dan `Panggung` mengatur lampu sorot stasiun.
  Umpan balik untuk pemain: `Ingat(...)` mencatat satu keputusan untuk kilas balik, `Aturan/Kesan.cs` memilih kata tuan rumah (dites), dan `Lab/Kesan.cs` menggambar sulur, taburan, serta foto sebelum dan sesudah. `PanelLab.Basi()` menandai umpan balik lama sebagai "Percobaan tadi" saat jawabannya diubah.
- `Medan.Daftar` mengembalikan semua hambatan seseorang di satu ruas; `Medan.Terbantu` menyebut siapa yang tertolong oleh satu perbaikan. Panel rencana dan pendapat tim memakai keduanya. `Medan.Nilai` memberi status ruas (Layak, Informasi, Pendamping, TidakLayak) untuk satu orang pada satu langkah; `Misi3.HitungUlang` mencari ulang rutenya saat fase berganti, perbaikan selesai, atau ada orang yang baru setuju.
- `Kode/Pembaca.cs` pengumuman untuk pembaca layar, masih uji coba.
- Teks 150% dan 200% memakai kelas `lega` di `Gaya.uss`. Label bawaan Unity punya padding sendiri, jadi baris rapat harus menghapusnya lewat `.lega ... Label`.
- `AgentScripts/Lihat.cs`: `Lihat.Setel` dengan `besar`, `besarkontras`, atau `biasa` memotret layar pada setelan itu tanpa menyentuh setelan pemain.
- `Uji.Ketik "Space*10,Digit2,Escape"` menekan tombol papan ketik saat Play, untuk mencoba jalur yang tidak dilewati robot (jawaban salah, keluar di tengah).
- Scene baru harus masuk `ProjectSettings/EditorBuildSettings.asset`. Di Editor scene tetap terbuka walau belum terdaftar di berkas itu, tetapi versi Windows tidak memuatnya.
- `Kode/Monyet.cs`: penguji acak yang menekan tombol sembarang dan mencatat galat serta kebuntuan, tidak ikut di versi akhir. Di Editor (mode Play): `Uji.Acak "misi,detik,benih,skala[,stasiun]"` lalu `Uji.Acak baca`. Benih yang sama mengulang urutan yang hampir sama.
- Hanya satu perpindahan layar pada satu waktu (`Permainan.BolehPindah`). Cara baru untuk berpindah misi atau ke menu harus lewat gerbang itu.
- `AgentScripts/Pose.cs`: `Pose.Potret "nama|lebar|id,id|pose,pose|sudut"` memotret tokoh pada pose tertentu tanpa mode Play. Jalankan setelah mengubah `olah_tokoh.py`; `Alat/blender/cek_tokoh.py` mengukur bagian kulit yang tertarik.
- `Kode/Kendali.cs` tombol. Setelan `lihat`: 0 mouse + panah, 1 panah saja, 2 mouse saja (panah untuk berjalan).
- `AgentScripts/Rekam.cs` (mode Play): `Tur` memotret layar sambil menekan tombol menu, `Film` memotret adegan pembuka satu per satu, `Kartu` membuat gambar kartu misi ke `Assets/_RWB/Gambar`.
- `AgentScripts/Bangun.cs`: membuat versi Windows, `Bangun.Jadi` dengan `uji` atau `rilis`.

## Kelancaran (AMD Radeon terintegrasi, Ryzen 5 5600H, 1920x1080)
- Batasnya kartu grafis. Penentu terbesar: `Depth Priming` di `PC_Renderer` harus tetap Forced, kalau tidak daun yang bertumpuk membuat kampus turun ke sekitar 28 fps.
- Mutu sedang: kampus 14-17 ms per gambar, ruang dalam 10-11 ms. Mutu tinggi: kampus 19-22 ms. SSAO memakai Interleaved Gradient + Bilateral; Blue Noise membuat dinding polos berbintik. Setelan tiap mutu ada di `Permainan.TerapkanMutu`.

- `Permainan.JagaLancar`: ketajaman turun bertahap bila lebih dari 8% gambar dalam sedetik lebih lama dari 23 ms, dan kembali penuh saat pindah tempat. Kampus berada tepat di batas 60 Hz, jadi tanpa ini gerak terasa tersendat.
- `Antarmuka.SiapkanHuruf`: semua huruf disiapkan di balik tabir pembuka. Tanpa ini tiap huruf baru di percakapan menahan permainan 25-80 ms. Kalau naskah memakai tanda baru (di luar ASCII), tambahkan ke daftarnya.
- Suara harus `Preload Audio Data` + `Load In Background` (diatur `Susun.Aset`); kalau tidak, bunyi pertama dibaca dari disk di tengah permainan.
- `PenyebarSalinan` mencicil pengurutan pohon 85 petak per gambar. Petak yang terlihat disatukan per jenis dan rincian, jadi satu jenis benda = paling banyak beberapa panggilan gambar.
- Putih mata ditandai uv.x = -1 oleh `ImporRWB.PutihMata` dan dimundurkan 4 mm oleh `KeLayar` di `RWBInti.hlsl`. Tanpa itu iris bisa hilang di balik bola mata.
- `RWB.exe -ukur` mengukur kelancaran, `-tekan` menguji tombol, `-uji` menjalankan robot. Jalankan satu per satu, karena `-uji` dan `-tekan` berebut kendali.
- Robot versi uji mencatat baris `SENDAT` untuk setiap gambar di atas 45 ms. `RWB.exe -uji 0,1,1,1 -profil` menyimpan `profil.raw` di folder data game, bisa dibuka di jendela Profiler atau diringkas dengan `Profil.Baca "berkas,45"` (AgentScripts/Profil.cs). Jenis huruf baru di `Gaya.uss` harus ikut disiapkan di `Antarmuka.SiapkanHuruf`, kalau tidak setiap huruf barunya menahan layar 60-80 ms.
- Uji `-tekan` perlu jendela yang aktif. Kalau dijalankan dari skrip, dua cek menu pertama gagal karena Windows tidak memberi fokus.

## Harus dicek manusia
- Naskah tokoh perlu dibaca orang dengan pengalaman hidup yang sesuai.
- Uji main dengan pemain sungguhan (SUS, tes awal dan akhir) belum dilakukan.
- Halaman Tentang: ejaan nama anggota, filosofi nama SALVIA yang disusun dari arti kata, dan sebutan gedung serta unit layanan disabilitas UB perlu dipastikan. Lambang UB belum dipakai karena perlu izin.
